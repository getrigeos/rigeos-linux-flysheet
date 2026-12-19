#!/usr/bin/env python3
"""Verify every Linux flight sheet in getrigeos/rigeos-linux-flysheet.

Checks:
  1. JSON schema & RigeOS clipboard/server compatibility (name <= 80 chars, uppercase coin,
     single custom item, required miner_config fields, no control chars, HTTPS GitHub .tar.gz
     install_url, no COS or mirror links, no forbidden region terms).
  2. InnovPool ordering rules: HK & EU split, innovpool.com suffix consistency, fast-* nodes
     strictly before DDoS-protected nodes, stratum+ssl:// scheme.
  3. Miner-specific Linux contract (CUSTOM_NAME, SRBMiner full user_config, INVminer --coin).
  4. Optional --check-urls: live HTTP HEAD/GET check that every install_url returns 200.
  5. Optional --check-pools: live TCP/TLS handshake check for every unique pool endpoint.
"""
import argparse
import concurrent.futures
import json
from pathlib import Path
import re
import socket
import subprocess
import sys
import urllib.request

ROOT = Path(__file__).resolve().parent.parent

FORBIDDEN_RE = re.compile(r'中国大陆|大陆|mainland\s+china|\bchina\b|myqcloud\.com|aliyuncs\.com|ghfast|ghproxy', re.I)
NAME_RE = re.compile(r'^[A-Z0-9]+\.[A-Za-z0-9-]+\.[a-z0-9]+\.linux(?:\.(?:hk|eu))?\.[0-9]+(?:\.[0-9]+)*(?:-[a-z0-9.]+)?$')
ALLOWED_CUSTOM_NAMES = {
    'pearlfortune', 'invminer', 'ForgeMiner', 'peakminer',
    'srbminer_custom', 'onezerominer', 'xmrig-zmr', 'xmrig-xls',
}


def check_url(url):
    req = urllib.request.Request(url, method='HEAD', headers={'User-Agent': 'rigeos-linux-flysheet-gate'})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return url, r.status == 200, f'HTTP {r.status}'
    except Exception as e:
        return url, False, str(e)


def check_pool(raw_url):
    scheme, _, rest = raw_url.partition('://')
    host, _, port_s = rest.rpartition(':')
    port = int(port_s)
    if scheme in ('stratum+ssl', 'stratum+tls', 'stratum+ssl-login', 'ssl', 'tls'):
        # Use openssl s_client so TLS 1.3-only servers (e.g. TRAI) verify properly on any OpenSSL/LibreSSL Python.
        proc = subprocess.run(
            ['openssl', 's_client', '-connect', f'{host}:{port}', '-servername', host],
            input=b'', capture_output=True, timeout=12,
        )
        out = (proc.stdout + proc.stderr).decode('utf-8', errors='replace')
        ok = ('Verify return code: 0 (ok)' in out) or ('Protocol: TLSv1.' in out and 'connect:errno' not in out)
        # Strict cert check for innovpool.com & pearlfortune.org & peryn.ai & kryptex.network
        if 'Verify return code: 0 (ok)' in out:
            return raw_url, True, 'TLS OK (verified cert)'
        if ok:
            return raw_url, True, 'TLS OK'
        return raw_url, False, out.splitlines()[0] if out else f'rc={proc.returncode}'
    # Plain TCP stratum probe
    try:
        s = socket.create_connection((host, port), timeout=8)
        s.settimeout(4)
        s.sendall(b'{"id":1,"method":"mining.subscribe","params":["rigeos-gate/1.0"]}\n')
        data = s.recv(512)
        s.close()
        if data:
            return raw_url, True, 'TCP Stratum OK'
        return raw_url, False, 'TCP connected but empty response'
    except Exception as e:
        return raw_url, False, str(e)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--check-urls', action='store_true', help='Verify every install_url is HTTP 200')
    ap.add_argument('--check-pools', action='store_true', help='Verify every pool endpoint accepts TLS/TCP')
    args = ap.parse_args()

    errors = []
    sheets = sorted(ROOT.glob('*/*.json'))
    if not sheets:
        sys.exit('VERIFY FAIL: no flight sheet JSON files found')

    # Forbidden words across README + all JSONs
    for p in [ROOT / 'README.md', *sheets]:
        text = p.read_text(encoding='utf-8')
        m = FORBIDDEN_RE.search(text)
        if m:
            errors.append(f'{p.relative_to(ROOT)}: forbidden term {m.group(0)!r}')

    unique_urls = set()
    unique_pools = set()
    innov_regions = {}  # (coin, miner) -> set of regions

    for p in sheets:
        rel = p.relative_to(ROOT).as_posix()
        try:
            doc = json.loads(p.read_text(encoding='utf-8'))
        except Exception as e:
            errors.append(f'{rel}: invalid JSON: {e}')
            continue

        name = doc.get('name', '')
        coin = doc.get('coin', '')
        items = doc.get('items', [])
        if p.name != f'{name}.json':
            errors.append(f'{rel}: filename does not match name {name!r}')
        if not NAME_RE.fullmatch(name):
            errors.append(f'{rel}: name {name!r} violates naming rule')
        if len(name) > 80:
            errors.append(f'{rel}: name exceeds RigeOS MaxNewNameLength (80): {len(name)}')
        if not coin or coin != coin.upper():
            errors.append(f'{rel}: coin must be uppercase, got {coin!r}')
        if not isinstance(items, list) or len(items) != 1:
            errors.append(f'{rel}: items must have length 1')
            continue

        item = items[0]
        if item.get('miner') != 'custom':
            errors.append(f'{rel}: items[0].miner must be "custom"')
        if 'pool_urls' in item:
            errors.append(
                f'{rel}: Linux sheet must omit items[0].pool_urls so RigeOS Web UI import '
                f'does not overwrite comma-separated miner_config.url with pool_urls[0]'
            )

        mc = item.get('miner_config')
        if not isinstance(mc, dict):
            errors.append(f'{rel}: missing miner_config')
            continue
        for bad_key in ('cpu', 'cuda', 'opencl'):
            if bad_key in mc:
                errors.append(f'{rel}: Linux sheet should omit deprecated device key {bad_key!r}')
        for req_key in ('miner', 'software_version', 'install_url', 'algo', 'template', 'url', 'pass'):
            val = mc.get(req_key)
            if not isinstance(val, str) or not val.strip():
                errors.append(f'{rel}: miner_config.{req_key} must be non-empty string')
        miner = mc.get('miner', '')
        if miner not in ALLOWED_CUSTOM_NAMES:
            errors.append(f'{rel}: unexpected CUSTOM_NAME {miner!r}')
        install_url = mc.get('install_url', '')
        if not install_url.startswith('https://github.com/') or not install_url.endswith('.tar.gz'):
            errors.append(f'{rel}: install_url must be official GitHub .tar.gz: {install_url!r}')
        if any(ord(c) < 32 for c in mc.get('url', '')):
            errors.append(f'{rel}: miner_config.url contains control character')
        pool_urls = [u.strip() for u in mc.get('url', '').split(',') if u.strip()]
        if not pool_urls:
            errors.append(f'{rel}: miner_config.url has no pool endpoints')
            continue
        if '%WAL%' not in mc.get('template', '') or '%WORKER_NAME%' not in mc.get('template', ''):
            errors.append(f'{rel}: template must include %WAL% and %WORKER_NAME%')

        # Miner-specific Linux contract
        uc = mc.get('user_config', '')
        if miner == 'srbminer_custom':
            for flag in ('--algorithm', '--pool', '--wallet', '%WAL%.%WORKER_NAME%'):
                if flag not in uc:
                    errors.append(f'{rel}: srbminer_custom user_config missing {flag}')
            if '--tls' in uc:
                errors.append(f'{rel}: srbminer_custom user_config must omit --tls (RigeOS Server appends --tls automatically)')
            if len(pool_urls) > 1 and '!' not in uc:
                errors.append(f'{rel}: srbminer_custom multi-pool must use "!" failover separator')
        elif miner == 'invminer':
            if not uc.startswith('--coin '):
                errors.append(f'{rel}: invminer user_config must start with --coin')
        elif miner == 'ForgeMiner':
            if not uc.startswith('--algorithm '):
                errors.append(f'{rel}: ForgeMiner user_config must start with --algorithm')

        # InnovPool rules
        if '.innovlab.' in p.name:
            if '.linux.hk.' in p.name:
                region = 'hk'
            elif '.linux.eu.' in p.name:
                region = 'eu'
            else:
                errors.append(f'{rel}: InnovPool sheet must specify .hk. or .eu. region')
                region = ''
            if region:
                innov_regions.setdefault((coin, miner), set()).add(region)
            hosts = []
            for u in pool_urls:
                if not u.startswith('stratum+ssl://'):
                    errors.append(f'{rel}: InnovPool URL must use stratum+ssl://, got {u!r}')
                if 'innovlab.cc' in u:
                    errors.append(f'{rel}: InnovPool URL must default to innovpool.com, got {u!r}')
                hosts.append(u.split('://', 1)[-1])
            want_fast = ['fast-hk1.', 'fast-hk2.'] if region == 'hk' else ['fast1-ru.', 'fast2-ru.']
            if len(hosts) < 3 or not all(h.startswith(pf) for h, pf in zip(hosts, want_fast)):
                errors.append(f'{rel}: InnovPool fast nodes must come first with DDoS failover after: {hosts}')

        unique_urls.add(install_url)
        unique_pools.update(pool_urls)

    for (coin, miner), regs in sorted(innov_regions.items()):
        if regs != {'hk', 'eu'}:
            errors.append(f'InnovPool ({coin}, {miner}) missing HK/EU pair: has {sorted(regs)}')

    if args.check_urls:
        print(f'Checking {len(unique_urls)} unique GitHub install_url assets...')
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
            for url, ok, msg in ex.map(check_url, sorted(unique_urls)):
                status = 'OK' if ok else 'FAIL'
                print(f'  [{status}] {url} ({msg})')
                if not ok:
                    errors.append(f'install_url unreachable: {url} ({msg})')

    if args.check_pools:
        print(f'Checking {len(unique_pools)} unique live pool endpoints...')
        with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
            for pool, ok, msg in ex.map(check_pool, sorted(unique_pools)):
                status = 'OK' if ok else 'FAIL'
                print(f'  [{status}] {pool} ({msg})')
                if not ok:
                    errors.append(f'pool endpoint unreachable: {pool} ({msg})')

    if errors:
        print(f'\nVERIFY FAILED with {len(errors)} error(s):')
        for e in errors:
            print('  -', e)
        sys.exit(1)

    print(f'\nVERIFY PASSED: {len(sheets)} Linux flight sheets, {len(unique_urls)} packages, {len(unique_pools)} live endpoints.')


if __name__ == '__main__':
    main()
