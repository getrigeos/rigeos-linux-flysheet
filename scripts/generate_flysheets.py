#!/usr/bin/env python3
"""Generate and check RigeOS Linux flight sheets and bilingual README.

Single source of truth for getrigeos/rigeos-linux-flysheet.
Follows the same structural, naming, failover, and bilingual rules as
getrigeos/rigeos-win-client/rigeos-win-flysheet.

Usage:
    python3 scripts/generate_flysheets.py           # regenerate all JSONs + README.md
    python3 scripts/generate_flysheets.py --check   # fail if any file differs or stale files exist
"""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent

# Official GitHub Linux custom miner releases (HiveOS / RigeOS Linux .tar.gz format).
# `miner` MUST match CUSTOM_NAME in the package's h-manifest.conf.
MINERS = {
    'pfminer': {
        'label': 'pfminer',
        'miner': 'pearlfortune',
        'software_version': '2.4.8',
        'install_url': 'https://github.com/pearlfortune/pearl-miner/releases/download/v2.4.8/pearlfortune-v2.4.8.tar.gz',
        'release_page': 'https://github.com/pearlfortune/pearl-miner/releases/latest',
    },
    'INVminer': {
        'label': 'INVminer',
        'miner': 'invminer',
        'software_version': '2.3.0.12',
        'install_url': 'https://github.com/getrigeos/INVminer-Release/releases/download/v2.3.0.12/invminer-2.3.0.12.tar.gz',
        'release_page': 'https://github.com/getrigeos/INVminer-Release/releases/latest',
    },
    'ForgeMiner': {
        'label': 'ForgeMiner',
        'miner': 'ForgeMiner',
        'software_version': '2.2.0',
        'install_url': 'https://github.com/0xHashRaptor/ForgeMiner/releases/download/v2.2.0/ForgeMiner-2.2.0.tar.gz',
        'release_page': 'https://github.com/0xHashRaptor/ForgeMiner/releases/latest',
    },
    'PeakMiner': {
        'label': 'PeakMiner',
        'miner': 'peakminer',
        'software_version': '2.22.6',
        'install_url': 'https://github.com/peakminer/peakminer/releases/download/v2.22.6/peakminer-2.22.6.tar.gz',
        'release_page': 'https://github.com/peakminer/peakminer/releases/latest',
    },
    'SRBMiner-Multi': {
        'label': 'SRBMiner-Multi',
        'miner': 'srbminer_custom',
        'software_version': '3.9.8',
        'install_url': 'https://github.com/doktor83/SRBMiner-Multi/releases/download/3.9.8/srbminer_custom-3.9.8.tar.gz',
        'release_page': 'https://github.com/doktor83/SRBMiner-Multi/releases/latest',
    },
    'onezerominer': {
        'label': 'onezerominer',
        'miner': 'onezerominer',
        'software_version': '1.8.7',
        'install_url': 'https://github.com/OneZeroMiner/onezerominer/releases/download/v1.8.7/onezerominer-1.8.7.tar.gz',
        'release_page': 'https://github.com/OneZeroMiner/onezerominer/releases/latest',
    },
    'xmrig-zmr': {
        'label': 'xmrig-zmr',
        'miner': 'xmrig-zmr',
        'software_version': '6.26.0-zmr.1',
        'install_url': 'https://github.com/getrigeos/xmrig-zmr/releases/download/v6.26.0-zmr.1/xmrig-zmr-6.26.0_zmr.1.tar.gz',
        'release_page': 'https://github.com/getrigeos/xmrig-zmr/releases/latest',
    },
    'xmrig-xls': {
        'label': 'xmrig-xls',
        'miner': 'xmrig-xls',
        'software_version': '6.27.0-xls.3',
        'install_url': 'https://github.com/getrigeos/xmrig-xls/releases/download/v6.27.0-xls.3/xmrig-xls-6.27.0_xls.3.tar.gz',
        'release_page': 'https://github.com/getrigeos/xmrig-xls/releases/latest',
    },
}

# Miner's real algorithm name per coin (verified against each Linux package's h-config.sh / h-run.sh).
ALGOS = {
    'pfminer': {'PEARL': 'pearlhash', 'QUAN': 'quantus'},
    'INVminer': {
        'PROX': 'proxima', 'NEB': 'neb', 'QUAN': 'quan',
        'NOID': 'noid', 'MCA': 'mca', 'Z0': 'z0', 'TRAI': 'trai',
    },
    'ForgeMiner': {'PEARL': 'pearlhash', 'PROX': 'prox', 'NEB': 'neb', 'QUAN': 'quantus', 'NOID': 'noid'},
    'PeakMiner': {'PEARL': 'pearlhash', 'NEB': 'neb', 'QUAN': 'quantus', 'NOID': 'parano1d'},
    'SRBMiner-Multi': {'PEARL': 'pearlhash', 'NEB': 'neb', 'QUAN': 'quantus', 'NOID': 'noid'},
    'onezerominer': {'PEARL': 'pearlhash', 'QUAN': 'quantus'},
    'xmrig-zmr': {'ZMR': 'rx/zecnero2'},
    'xmrig-xls': {'XLS': 'rx/0'},
}

# Folder / filename coin prefix (PEARL sheets live in PRL/ to match rigeos-win-flysheet).
DIR_COINS = {'PEARL': 'PRL'}

# Official verified pool endpoints (fast nodes strictly first, DDoS-protected nodes as failover).
POOLS = {
    # Pearl (PRL) external pools
    ('PEARL', 'pearlfortune', ''): [
        'stratum+ssl://global.pearlfortune.org:443',
        'stratum+ssl://jp.pearlfortune.org:443',
    ],
    ('PEARL', 'pearlfortune_3p', ''): [
        'stratum+ssl://global.pearlfortune.org:8888',
        'stratum+ssl://jp.pearlfortune.org:8888',
    ],
    ('PEARL', 'kryptex', ''): [
        'stratum+ssl://prl.kryptex.network:8048',
        'stratum+ssl://prl-hk.kryptex.network:8048',
        'stratum+ssl://prl-eu.kryptex.network:8048',
    ],
    ('PEARL', 'peryn', ''): [
        'stratum+ssl://pool.peryn.ai:3443',
        'stratum+ssl://hk.pool.peryn.ai:3443',
        'stratum+ssl://us.pool.peryn.ai:3443',
    ],
    ('PEARL', 'f2pool', ''): [
        'stratum+tcp://pearl.f2pool.com:5500',
    ],
    # Quantus (QUAN)
    ('QUAN', 'pearlfortune', ''): [
        'stratum+ssl-login://quantus.pearlfortune.org:7000',
    ],
    ('QUAN', 'kryptex', ''): [
        'stratum+ssl://qtc.kryptex.network:8049',
        'stratum+ssl://qtc-hk.kryptex.network:8049',
        'stratum+ssl://qtc-eu.kryptex.network:8049',
    ],
    ('QUAN', 'innovlab', 'hk'): [
        'stratum+ssl://fast-hk1.innovpool.com:23543',
        'stratum+ssl://fast-hk2.innovpool.com:23543',
        'stratum+ssl://hk.innovpool.com:23543',
    ],
    ('QUAN', 'innovlab', 'eu'): [
        'stratum+ssl://fast1-ru.innovpool.com:23543',
        'stratum+ssl://fast2-ru.innovpool.com:23543',
        'stratum+ssl://eu3.innovpool.com:23543',
    ],
    # PROX (InnovPool 19701)
    ('PROX', 'innovlab', 'hk'): [
        'stratum+ssl://fast-hk1.innovpool.com:19701',
        'stratum+ssl://fast-hk2.innovpool.com:19701',
        'stratum+ssl://hk.innovpool.com:19701',
    ],
    ('PROX', 'innovlab', 'eu'): [
        'stratum+ssl://fast1-ru.innovpool.com:19701',
        'stratum+ssl://fast2-ru.innovpool.com:19701',
        'stratum+ssl://eu3.innovpool.com:19701',
    ],
    # NEB (InnovPool 4370)
    ('NEB', 'innovlab', 'hk'): [
        'stratum+ssl://fast-hk1.innovpool.com:4370',
        'stratum+ssl://fast-hk2.innovpool.com:4370',
        'stratum+ssl://hk.innovpool.com:4370',
    ],
    ('NEB', 'innovlab', 'eu'): [
        'stratum+ssl://fast1-ru.innovpool.com:4370',
        'stratum+ssl://fast2-ru.innovpool.com:4370',
        'stratum+ssl://eu3.innovpool.com:4370',
        'stratum+ssl://neb.innovpool.com:4370',
    ],
    # NOID (InnovPool 23843; fast first, verified TLS endpoints)
    ('NOID', 'innovlab', 'hk'): [
        'stratum+ssl://fast-hk1.innovpool.com:23843',
        'stratum+ssl://fast-hk2.innovpool.com:23843',
        'stratum+ssl://hk.innovpool.com:23843',
        'stratum+ssl://hk2.innovpool.com:23843',
    ],
    ('NOID', 'innovlab', 'eu'): [
        'stratum+ssl://fast1-ru.innovpool.com:23843',
        'stratum+ssl://fast2-ru.innovpool.com:23843',
        'stratum+ssl://global.innovpool.com:23843',
    ],
    # MCA (InnovPool 23943)
    ('MCA', 'innovlab', 'hk'): [
        'stratum+ssl://fast-hk1.innovpool.com:23943',
        'stratum+ssl://fast-hk2.innovpool.com:23943',
        'stratum+ssl://hk.innovpool.com:23943',
        'stratum+ssl://hk2.innovpool.com:23943',
    ],
    ('MCA', 'innovlab', 'eu'): [
        'stratum+ssl://fast1-ru.innovpool.com:23943',
        'stratum+ssl://fast2-ru.innovpool.com:23943',
        'stratum+ssl://eu3.innovpool.com:23943',
        'stratum+ssl://global.innovpool.com:23943',
    ],
    # Z0 (InnovPool 24143)
    ('Z0', 'innovlab', 'hk'): [
        'stratum+ssl://fast-hk1.innovpool.com:24143',
        'stratum+ssl://fast-hk2.innovpool.com:24143',
        'stratum+ssl://hk.innovpool.com:24143',
        'stratum+ssl://hk2.innovpool.com:24143',
    ],
    ('Z0', 'innovlab', 'eu'): [
        'stratum+ssl://fast1-ru.innovpool.com:24143',
        'stratum+ssl://fast2-ru.innovpool.com:24143',
        'stratum+ssl://eu3.innovpool.com:24143',
        'stratum+ssl://global.innovpool.com:24143',
    ],
    # TRAI (InnovPool 24243)
    ('TRAI', 'innovlab', 'hk'): [
        'stratum+ssl://fast-hk1.innovpool.com:24243',
        'stratum+ssl://fast-hk2.innovpool.com:24243',
        'stratum+ssl://hk.innovpool.com:24243',
        'stratum+ssl://hk2.innovpool.com:24243',
    ],
    ('TRAI', 'innovlab', 'eu'): [
        'stratum+ssl://fast1-ru.innovpool.com:24243',
        'stratum+ssl://fast2-ru.innovpool.com:24243',
        'stratum+ssl://eu3.innovpool.com:24243',
        'stratum+ssl://global.innovpool.com:24243',
    ],
    # ZMR (InnovPool 24443, CPU rx/zecnero2)
    ('ZMR', 'innovlab', 'hk'): [
        'stratum+ssl://fast-hk1.innovpool.com:24443',
        'stratum+ssl://fast-hk2.innovpool.com:24443',
        'stratum+ssl://hk.innovpool.com:24443',
        'stratum+ssl://hk2.innovpool.com:24443',
    ],
    ('ZMR', 'innovlab', 'eu'): [
        'stratum+ssl://fast1-ru.innovpool.com:24443',
        'stratum+ssl://fast2-ru.innovpool.com:24443',
        'stratum+ssl://eu3.innovpool.com:24443',
        'stratum+ssl://global.innovpool.com:24443',
    ],
    # XLS (InnovPool 24043, CPU rx/0)
    ('XLS', 'innovlab', 'hk'): [
        'stratum+ssl://fast-hk1.innovpool.com:24043',
        'stratum+ssl://fast-hk2.innovpool.com:24043',
        'stratum+ssl://hk.innovpool.com:24043',
        'stratum+ssl://hk2.innovpool.com:24043',
    ],
    ('XLS', 'innovlab', 'eu'): [
        'stratum+ssl://fast1-ru.innovpool.com:24043',
        'stratum+ssl://fast2-ru.innovpool.com:24043',
        'stratum+ssl://eu3.innovpool.com:24043',
        'stratum+ssl://global.innovpool.com:24043',
    ],
}

# Ordered specification of every Linux flight sheet:
# (coin, miner_key, pool_name, region, pool_lookup_key, en_pool_label, zh_pool_label)
SHEETS = [
    # --- PRL (PEARL) ---
    ('PEARL', 'pfminer', 'pearlfortune', '', 'pearlfortune',
     '[Pearl Fortune](https://pearlfortune.org/) (0% fee)', '[Pearl Fortune](https://pearlfortune.org/)（0% 抽水）'),
    ('PEARL', 'pfminer', 'kryptex', '', 'kryptex',
     '[Kryptex](https://pool.kryptex.com/)', '[Kryptex](https://pool.kryptex.com/)'),
    ('PEARL', 'pfminer', 'peryn', '', 'peryn',
     '[Peryn](https://peryn.ai/mine)', '[Peryn](https://peryn.ai/mine)'),
    ('PEARL', 'pfminer', 'f2pool', '', 'f2pool',
     '[F2Pool](https://www.f2pool.com/coin/pearl) (TCP, enter F2Pool account name as wallet)',
     '[F2Pool](https://www.f2pool.com/coin/pearl)（TCP，钱包栏填写 F2Pool 账户名）'),
    ('PEARL', 'onezerominer', 'pearlfortune', '', 'pearlfortune_3p',
     '[Pearl Fortune](https://pearlfortune.org/) (`:8888`)', '[Pearl Fortune](https://pearlfortune.org/)（`:8888`）'),
    ('PEARL', 'onezerominer', 'kryptex', '', 'kryptex',
     '[Kryptex](https://pool.kryptex.com/)', '[Kryptex](https://pool.kryptex.com/)'),
    ('PEARL', 'onezerominer', 'peryn', '', 'peryn',
     '[Peryn](https://peryn.ai/mine)', '[Peryn](https://peryn.ai/mine)'),
    ('PEARL', 'SRBMiner-Multi', 'pearlfortune', '', 'pearlfortune_3p',
     '[Pearl Fortune](https://pearlfortune.org/) (`:8888`)', '[Pearl Fortune](https://pearlfortune.org/)（`:8888`）'),
    ('PEARL', 'SRBMiner-Multi', 'kryptex', '', 'kryptex',
     '[Kryptex](https://pool.kryptex.com/)', '[Kryptex](https://pool.kryptex.com/)'),
    ('PEARL', 'SRBMiner-Multi', 'peryn', '', 'peryn',
     '[Peryn](https://peryn.ai/mine)', '[Peryn](https://peryn.ai/mine)'),
    ('PEARL', 'PeakMiner', 'pearlfortune', '', 'pearlfortune_3p',
     '[Pearl Fortune](https://pearlfortune.org/) (`:8888`)', '[Pearl Fortune](https://pearlfortune.org/)（`:8888`）'),
    ('PEARL', 'PeakMiner', 'kryptex', '', 'kryptex',
     '[Kryptex](https://pool.kryptex.com/)', '[Kryptex](https://pool.kryptex.com/)'),
    ('PEARL', 'PeakMiner', 'peryn', '', 'peryn',
     '[Peryn](https://peryn.ai/mine)', '[Peryn](https://peryn.ai/mine)'),
    ('PEARL', 'ForgeMiner', 'pearlfortune', '', 'pearlfortune_3p',
     '[Pearl Fortune](https://pearlfortune.org/) (`:8888`)', '[Pearl Fortune](https://pearlfortune.org/)（`:8888`）'),
    ('PEARL', 'ForgeMiner', 'kryptex', '', 'kryptex',
     '[Kryptex](https://pool.kryptex.com/)', '[Kryptex](https://pool.kryptex.com/)'),
    ('PEARL', 'ForgeMiner', 'peryn', '', 'peryn',
     '[Peryn](https://peryn.ai/mine)', '[Peryn](https://peryn.ai/mine)'),

    # --- QUAN ---
    ('QUAN', 'pfminer', 'pearlfortune', '', 'pearlfortune',
     '[Pearl Fortune](https://pearlfortune.org/) (0% Miner Fee, `stratum+ssl-login://`)',
     '[Pearl Fortune](https://pearlfortune.org/)（PF 池免费 0% 抽水，`stratum+ssl-login://`）'),
    ('QUAN', 'pfminer', 'kryptex', '', 'kryptex',
     '[Kryptex](https://pool.kryptex.com/)', '[Kryptex](https://pool.kryptex.com/)'),
    ('QUAN', 'pfminer', 'innovlab', 'hk', 'innovlab',
     'HK · [InnovPool](https://quan.innovpool.com/) (`fast` → DDoS)',
     'HK · [InnovPool](https://quan.innovpool.com/)（`fast` → 高防）'),
    ('QUAN', 'pfminer', 'innovlab', 'eu', 'innovlab',
     'EU · [InnovPool](https://quan.innovpool.com/) (`fast` → DDoS)',
     'EU · [InnovPool](https://quan.innovpool.com/)（`fast` → 高防）'),
    ('QUAN', 'INVminer', 'innovlab', 'hk', 'innovlab',
     'HK · [InnovPool](https://quan.innovpool.com/) (`fast` → DDoS)',
     'HK · [InnovPool](https://quan.innovpool.com/)（`fast` → 高防）'),
    ('QUAN', 'INVminer', 'innovlab', 'eu', 'innovlab',
     'EU · [InnovPool](https://quan.innovpool.com/) (`fast` → DDoS)',
     'EU · [InnovPool](https://quan.innovpool.com/)（`fast` → 高防）'),
    ('QUAN', 'INVminer', 'kryptex', '', 'kryptex',
     '[Kryptex](https://pool.kryptex.com/)', '[Kryptex](https://pool.kryptex.com/)'),
    ('QUAN', 'onezerominer', 'innovlab', 'hk', 'innovlab',
     'HK · [InnovPool](https://quan.innovpool.com/) (`fast` → DDoS)',
     'HK · [InnovPool](https://quan.innovpool.com/)（`fast` → 高防）'),
    ('QUAN', 'onezerominer', 'innovlab', 'eu', 'innovlab',
     'EU · [InnovPool](https://quan.innovpool.com/) (`fast` → DDoS)',
     'EU · [InnovPool](https://quan.innovpool.com/)（`fast` → 高防）'),
    ('QUAN', 'onezerominer', 'kryptex', '', 'kryptex',
     '[Kryptex](https://pool.kryptex.com/)', '[Kryptex](https://pool.kryptex.com/)'),
    ('QUAN', 'SRBMiner-Multi', 'innovlab', 'hk', 'innovlab',
     'HK · [InnovPool](https://quan.innovpool.com/) (`fast` → DDoS)',
     'HK · [InnovPool](https://quan.innovpool.com/)（`fast` → 高防）'),
    ('QUAN', 'SRBMiner-Multi', 'innovlab', 'eu', 'innovlab',
     'EU · [InnovPool](https://quan.innovpool.com/) (`fast` → DDoS)',
     'EU · [InnovPool](https://quan.innovpool.com/)（`fast` → 高防）'),
    ('QUAN', 'SRBMiner-Multi', 'kryptex', '', 'kryptex',
     '[Kryptex](https://pool.kryptex.com/)', '[Kryptex](https://pool.kryptex.com/)'),
    ('QUAN', 'PeakMiner', 'innovlab', 'hk', 'innovlab',
     'HK · [InnovPool](https://quan.innovpool.com/) (`fast` → DDoS)',
     'HK · [InnovPool](https://quan.innovpool.com/)（`fast` → 高防）'),
    ('QUAN', 'PeakMiner', 'innovlab', 'eu', 'innovlab',
     'EU · [InnovPool](https://quan.innovpool.com/) (`fast` → DDoS)',
     'EU · [InnovPool](https://quan.innovpool.com/)（`fast` → 高防）'),
    ('QUAN', 'PeakMiner', 'kryptex', '', 'kryptex',
     '[Kryptex](https://pool.kryptex.com/)', '[Kryptex](https://pool.kryptex.com/)'),
    ('QUAN', 'ForgeMiner', 'innovlab', 'hk', 'innovlab',
     'HK · [InnovPool](https://quan.innovpool.com/) (`fast` → DDoS)',
     'HK · [InnovPool](https://quan.innovpool.com/)（`fast` → 高防）'),
    ('QUAN', 'ForgeMiner', 'innovlab', 'eu', 'innovlab',
     'EU · [InnovPool](https://quan.innovpool.com/) (`fast` → DDoS)',
     'EU · [InnovPool](https://quan.innovpool.com/)（`fast` → 高防）'),
    ('QUAN', 'ForgeMiner', 'kryptex', '', 'kryptex',
     '[Kryptex](https://pool.kryptex.com/)', '[Kryptex](https://pool.kryptex.com/)'),

    # --- PROX ---
    ('PROX', 'INVminer', 'innovlab', 'hk', 'innovlab',
     'HK · [InnovPool](https://prox.innovpool.com/) (`fast` → DDoS)',
     'HK · [InnovPool](https://prox.innovpool.com/)（`fast` → 高防）'),
    ('PROX', 'INVminer', 'innovlab', 'eu', 'innovlab',
     'EU · [InnovPool](https://prox.innovpool.com/) (`fast` → DDoS)',
     'EU · [InnovPool](https://prox.innovpool.com/)（`fast` → 高防）'),
    ('PROX', 'ForgeMiner', 'innovlab', 'hk', 'innovlab',
     'HK · [InnovPool](https://prox.innovpool.com/) (`fast` → DDoS)',
     'HK · [InnovPool](https://prox.innovpool.com/)（`fast` → 高防）'),
    ('PROX', 'ForgeMiner', 'innovlab', 'eu', 'innovlab',
     'EU · [InnovPool](https://prox.innovpool.com/) (`fast` → DDoS)',
     'EU · [InnovPool](https://prox.innovpool.com/)（`fast` → 高防）'),

    # --- NEB ---
    ('NEB', 'INVminer', 'innovlab', 'hk', 'innovlab',
     'HK · [InnovPool](https://neb.innovpool.com/) (`fast` → DDoS)',
     'HK · [InnovPool](https://neb.innovpool.com/)（`fast` → 高防）'),
    ('NEB', 'INVminer', 'innovlab', 'eu', 'innovlab',
     'EU · [InnovPool](https://neb.innovpool.com/) (`fast` → DDoS)',
     'EU · [InnovPool](https://neb.innovpool.com/)（`fast` → 高防）'),
    ('NEB', 'ForgeMiner', 'innovlab', 'hk', 'innovlab',
     'HK · [InnovPool](https://neb.innovpool.com/) (`fast` → DDoS)',
     'HK · [InnovPool](https://neb.innovpool.com/)（`fast` → 高防）'),
    ('NEB', 'ForgeMiner', 'innovlab', 'eu', 'innovlab',
     'EU · [InnovPool](https://neb.innovpool.com/) (`fast` → DDoS)',
     'EU · [InnovPool](https://neb.innovpool.com/)（`fast` → 高防）'),
    ('NEB', 'PeakMiner', 'innovlab', 'hk', 'innovlab',
     'HK · [InnovPool](https://neb.innovpool.com/) (`fast` → DDoS)',
     'HK · [InnovPool](https://neb.innovpool.com/)（`fast` → 高防）'),
    ('NEB', 'PeakMiner', 'innovlab', 'eu', 'innovlab',
     'EU · [InnovPool](https://neb.innovpool.com/) (`fast` → DDoS)',
     'EU · [InnovPool](https://neb.innovpool.com/)（`fast` → 高防）'),
    ('NEB', 'SRBMiner-Multi', 'innovlab', 'hk', 'innovlab',
     'HK · [InnovPool](https://neb.innovpool.com/) (`fast` → DDoS)',
     'HK · [InnovPool](https://neb.innovpool.com/)（`fast` → 高防）'),
    ('NEB', 'SRBMiner-Multi', 'innovlab', 'eu', 'innovlab',
     'EU · [InnovPool](https://neb.innovpool.com/) (`fast` → DDoS)',
     'EU · [InnovPool](https://neb.innovpool.com/)（`fast` → 高防）'),

    # --- NOID ---
    ('NOID', 'INVminer', 'innovlab', 'hk', 'innovlab',
     'HK · [InnovPool](https://noid.innovpool.com/) (`fast` → DDoS)',
     'HK · [InnovPool](https://noid.innovpool.com/)（`fast` → 高防）'),
    ('NOID', 'INVminer', 'innovlab', 'eu', 'innovlab',
     'EU · [InnovPool](https://noid.innovpool.com/) (`fast` → DDoS)',
     'EU · [InnovPool](https://noid.innovpool.com/)（`fast` → 高防）'),
    ('NOID', 'ForgeMiner', 'innovlab', 'hk', 'innovlab',
     'HK · [InnovPool](https://noid.innovpool.com/) (`fast` → DDoS)',
     'HK · [InnovPool](https://noid.innovpool.com/)（`fast` → 高防）'),
    ('NOID', 'ForgeMiner', 'innovlab', 'eu', 'innovlab',
     'EU · [InnovPool](https://noid.innovpool.com/) (`fast` → DDoS)',
     'EU · [InnovPool](https://noid.innovpool.com/)（`fast` → 高防）'),
    ('NOID', 'PeakMiner', 'innovlab', 'hk', 'innovlab',
     'HK · [InnovPool](https://noid.innovpool.com/) (`fast` → DDoS)',
     'HK · [InnovPool](https://noid.innovpool.com/)（`fast` → 高防）'),
    ('NOID', 'PeakMiner', 'innovlab', 'eu', 'innovlab',
     'EU · [InnovPool](https://noid.innovpool.com/) (`fast` → DDoS)',
     'EU · [InnovPool](https://noid.innovpool.com/)（`fast` → 高防）'),
    ('NOID', 'SRBMiner-Multi', 'innovlab', 'hk', 'innovlab',
     'HK · [InnovPool](https://noid.innovpool.com/) (`fast` → DDoS)',
     'HK · [InnovPool](https://noid.innovpool.com/)（`fast` → 高防）'),
    ('NOID', 'SRBMiner-Multi', 'innovlab', 'eu', 'innovlab',
     'EU · [InnovPool](https://noid.innovpool.com/) (`fast` → DDoS)',
     'EU · [InnovPool](https://noid.innovpool.com/)（`fast` → 高防）'),

    # --- MCA ---
    ('MCA', 'INVminer', 'innovlab', 'hk', 'innovlab',
     'HK · [InnovPool](https://mca.innovpool.com/) (`fast` → DDoS)',
     'HK · [InnovPool](https://mca.innovpool.com/)（`fast` → 高防）'),
    ('MCA', 'INVminer', 'innovlab', 'eu', 'innovlab',
     'EU · [InnovPool](https://mca.innovpool.com/) (`fast` → DDoS)',
     'EU · [InnovPool](https://mca.innovpool.com/)（`fast` → 高防）'),

    # --- Z0 ---
    ('Z0', 'INVminer', 'innovlab', 'hk', 'innovlab',
     'HK · [InnovPool](https://z0.innovpool.com/) (`fast` → DDoS)',
     'HK · [InnovPool](https://z0.innovpool.com/)（`fast` → 高防）'),
    ('Z0', 'INVminer', 'innovlab', 'eu', 'innovlab',
     'EU · [InnovPool](https://z0.innovpool.com/) (`fast` → DDoS)',
     'EU · [InnovPool](https://z0.innovpool.com/)（`fast` → 高防）'),

    # --- TRAI ---
    ('TRAI', 'INVminer', 'innovlab', 'hk', 'innovlab',
     'HK · [InnovPool](https://trai.innovpool.com/) (`fast` → DDoS)',
     'HK · [InnovPool](https://trai.innovpool.com/)（`fast` → 高防）'),
    ('TRAI', 'INVminer', 'innovlab', 'eu', 'innovlab',
     'EU · [InnovPool](https://trai.innovpool.com/) (`fast` → DDoS)',
     'EU · [InnovPool](https://trai.innovpool.com/)（`fast` → 高防）'),

    # --- ZMR (CPU) ---
    ('ZMR', 'xmrig-zmr', 'innovlab', 'hk', 'innovlab',
     'HK · [InnovPool](https://zmr.innovpool.com/) (`fast` → DDoS, CPU)',
     'HK · [InnovPool](https://zmr.innovpool.com/)（`fast` → 高防，CPU）'),
    ('ZMR', 'xmrig-zmr', 'innovlab', 'eu', 'innovlab',
     'EU · [InnovPool](https://zmr.innovpool.com/) (`fast` → DDoS, CPU)',
     'EU · [InnovPool](https://zmr.innovpool.com/)（`fast` → 高防，CPU）'),

    # --- XLS (CPU) ---
    ('XLS', 'xmrig-xls', 'innovlab', 'hk', 'innovlab',
     'HK · [InnovPool](https://xls.innovpool.com/) (`fast` → DDoS, CPU)',
     'HK · [InnovPool](https://xls.innovpool.com/)（`fast` → 高防，CPU）'),
    ('XLS', 'xmrig-xls', 'innovlab', 'eu', 'innovlab',
     'EU · [InnovPool](https://xls.innovpool.com/) (`fast` → DDoS, CPU)',
     'EU · [InnovPool](https://xls.innovpool.com/)（`fast` → 高防，CPU）'),
]


def _strip_scheme(url):
    return url.split('://', 1)[1] if '://' in url else url


def _is_tls(url):
    return url.lower().startswith(('stratum+ssl://', 'stratum+tls://', 'stratum+ssl-login://', 'ssl://', 'tls://'))


def build_user_config(miner_key, coin, algo, pools):
    if miner_key == 'INVminer':
        coin_flag = {'PROX': 'proxima'}.get(coin, coin.lower())
        if coin in ('PROX', 'NEB', 'NOID'):
            return f'--coin {coin_flag} --pool-failover-mode primary'
        return f'--coin {coin_flag}'
    if miner_key == 'ForgeMiner':
        return f'--algorithm {algo}'
    if miner_key == 'SRBMiner-Multi':
        # Official srbminer_custom h-config.sh ONLY reads CUSTOM_USER_CONFIG.
        # SRBMiner-Multi uses '!' as failover pool separator (not ',').
        # Use stratum+ssl:// per pool so standalone HiveOS/SRBMiner enables TLS, and
        # omit --tls because RigeOS Server automatically appends --tls true/false for srbminer_custom.
        pool_list = '!'.join(pools)
        return (
            f'--disable-cpu --algorithm {algo} --pool {pool_list} '
            f'--wallet %WAL%.%WORKER_NAME% --password x'
        )
    return ''


def sheet_name(coin, miner_key, pool_name, region):
    prefix = DIR_COINS.get(coin, coin)
    ver = MINERS[miner_key]['software_version']
    reg = f'{region}.' if region else ''
    return f'{prefix}.{miner_key}.{pool_name}.linux.{reg}{ver}'


def build_sheet(coin, miner_key, pool_name, region, pool_lookup):
    m = MINERS[miner_key]
    algo = ALGOS[miner_key][coin]
    pools = POOLS[(coin, pool_lookup, region)]
    name = sheet_name(coin, miner_key, pool_name, region)
    # On Linux (hive_custom), RigeOS Server passes miner_config.url verbatim to CUSTOM_URL
    # and ignores items[0].pool_urls. Omitting pool_urls prevents the RigeOS Web UI import
    # normalization from overwriting miner_config.url with pool_urls[0] and dropping backup
    # endpoints. Comma-separated CUSTOM_URL works natively across pearlfortune, invminer,
    # ForgeMiner, peakminer, onezerominer, xmrig-zmr, xmrig-xls and passes validatePoolURL.
    miner_cfg = {
        'miner': m['miner'],
        'software_version': m['software_version'],
        'install_url': m['install_url'],
        'algo': algo,
        'template': '%WAL%.%WORKER_NAME%',
        'url': ','.join(pools),
        'pass': 'x',
    }
    user_config = build_user_config(miner_key, coin, algo, pools)
    if user_config:
        miner_cfg['user_config'] = user_config
    return {
        'name': name,
        'coin': coin,
        'items': [
            {
                'miner': 'custom',
                'miner_config': miner_cfg,
            }
        ],
    }


def render_json(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2) + '\n'


def build_readme():
    en_rows = []
    zh_rows = []
    for coin, miner_key, pool_name, region, pool_lookup, en_pool, zh_pool in SHEETS:
        folder = DIR_COINS.get(coin, coin)
        sname = sheet_name(coin, miner_key, pool_name, region)
        fname = f'{sname}.json'
        m = MINERS[miner_key]
        algo = ALGOS[miner_key][coin]
        pools = POOLS[(coin, pool_lookup, region)]
        uc = build_user_config(miner_key, coin, algo, pools)
        if miner_key == 'SRBMiner-Multi':
            params = f'`{algo}` · full CLI in `user_config`'
            params_zh = f'`{algo}` · 完整参数写入 `user_config`'
        elif uc:
            params = f'`{algo}` · `{uc}`'
            params_zh = f'`{algo}` · `{uc}`'
        else:
            params = f'`{algo}`'
            params_zh = f'`{algo}`'
        en_rows.append(
            f'| [{folder}]({folder}) | [{fname}]({folder}/{fname}) | {coin} | {en_pool} | '
            f'{miner_key} {m["software_version"]} | {params} |'
        )
        zh_rows.append(
            f'| [{folder}]({folder}) | [{fname}]({folder}/{fname}) | {coin} | {zh_pool} | '
            f'{miner_key} {m["software_version"]} | {params_zh} |'
        )

    en_table = '\n'.join(en_rows)
    zh_table = '\n'.join(zh_rows)

    return f"""# rigeos-linux-flysheet

Official Linux flight sheets for [RigeOS](https://rigeos.com/), organized into subfolders by coin with the same structure and validation rules as [rigeos-win-flysheet](https://github.com/getrigeos/rigeos-win-client/tree/main/rigeos-win-flysheet). Each JSON file is wallet-free and can be pasted directly via **Flight Sheets → Import from clipboard** in the RigeOS Web Console.

- **InnovPool (`innovpool.com`)**: separated into **HK (Asia)** and **EU (Europe)** with **low-latency `fast-*` endpoints first and DDoS-protected endpoints as failover** over `stratum+ssl://`. Covers all GPU and CPU coins on InnovPool (`PROX`, `NEB`, `QUAN`, `NOID`, `MCA`, `Z0`, `TRAI`, `ZMR`, `XLS`). (ASIC-only coins such as Pauli/HGN are not applicable to Linux rig flight sheets.)
- **External pools**: Pearl (`PRL` / `PEARL`) on [Pearl Fortune](https://pearlfortune.org/), [Kryptex](https://pool.kryptex.com/), [Peryn](https://peryn.ai/mine), and [F2Pool](https://www.f2pool.com/coin/pearl); Quantus (`QUAN`) on [InnovPool](https://quan.innovpool.com/), [Pearl Fortune](https://pearlfortune.org/), and [Kryptex](https://pool.kryptex.com/).
- **TLS / SSL**: All supported endpoints use `stratum+ssl://` (or `stratum+ssl-login://` for Pearl Fortune Quantus). F2Pool Pearl uses official TCP (`stratum+tcp://pearl.f2pool.com:5500`). If plaintext connections are unstable on your network, use SSL.

| Folder | File | Coin | Region / Pool | Miner | `algo` · `user_config` |
| --- | --- | --- | --- | --- | --- |
{en_table}

## Usage

1. Open the coin subfolder and copy the full JSON content for your pool and region (`hk` or `eu`).
2. In the RigeOS Web Console, go to **Flight Sheets → Import from clipboard**, paste the JSON, and click **Parse**.
3. Bind a wallet of the matching coin (`PEARL`, `QUAN`, `PROX`, `NEB`, `NOID`, `MCA`, `Z0`, `TRAI`, `ZMR`, or `XLS`). For F2Pool Pearl, enter your F2Pool account name in the wallet address field.
4. Save the flight sheet and dispatch it to your Linux rigs.

## Linux Miner Packages

Every `install_url` points directly to the miner author's official GitHub release `.tar.gz` package (no third-party mirrors):

- **pfminer (`pearlfortune`)**: [pearlfortune/pearl-miner](https://github.com/pearlfortune/pearl-miner/releases/latest) (`v{MINERS['pfminer']['software_version']}`). Supports `PEARL` (`PRL`) and `QUAN` (`QTC`), comma-separated multi-server `--proxy` failover, and SOCKS5 proxy (`--socks5`).
- **INVminer (`invminer`)**: [getrigeos/INVminer-Release](https://github.com/getrigeos/INVminer-Release/releases/latest) (`v{MINERS['INVminer']['software_version']}`). Supports `PROX`, `NEB`, `QUAN`, `NOID`, `MCA`, `Z0`, and `TRAI`.
- **ForgeMiner (`ForgeMiner`)**: [0xHashRaptor/ForgeMiner](https://github.com/0xHashRaptor/ForgeMiner/releases/latest) (`v{MINERS['ForgeMiner']['software_version']}`). Supports `PEARL`, `PROX`, `NEB`, `QUAN`, and `NOID`.
- **PeakMiner (`peakminer`)**: [peakminer/peakminer](https://github.com/peakminer/peakminer/releases/latest) (`v{MINERS['PeakMiner']['software_version']}`). Supports `PEARL`, `NEB`, `QUAN`, and `NOID`.
- **SRBMiner-Multi (`srbminer_custom`)**: [doktor83/SRBMiner-Multi](https://github.com/doktor83/SRBMiner-Multi/releases/latest) (`{MINERS['SRBMiner-Multi']['software_version']}`). Official Linux `h-config.sh` reads all arguments from `user_config`; RigeOS expands `%WAL%` and `%WORKER_NAME%` automatically before dispatch.
- **onezerominer (`onezerominer`)**: [OneZeroMiner/onezerominer](https://github.com/OneZeroMiner/onezerominer/releases/latest) (`v{MINERS['onezerominer']['software_version']}`). Supports `PEARL` and `QUAN`.
- **xmrig-zmr (`xmrig-zmr`)**: [getrigeos/xmrig-zmr](https://github.com/getrigeos/xmrig-zmr/releases/latest) (`v{MINERS['xmrig-zmr']['software_version']}`). CPU miner for Zecnero (`ZMR`, `rx/zecnero2`).
- **xmrig-xls (`xmrig-xls`)**: [getrigeos/xmrig-xls](https://github.com/getrigeos/xmrig-xls/releases/latest) (`v{MINERS['xmrig-xls']['software_version']}`). CPU miner for Scruple (`XLS`, `rx/0`).

## Verification

```sh
python3 scripts/generate_flysheets.py --check
python3 scripts/verify_flysheets.py --check-urls --check-pools
python3 .github/scripts/bilingual_check.py README.md
```

---

## 中文说明

[RigeOS](https://rigeos.com/) 官方 Linux 飞行表仓库，按币种分目录存放，采用与 [rigeos-win-flysheet](https://github.com/getrigeos/rigeos-win-client/tree/main/rigeos-win-flysheet) 一致的目录结构、命名规范与门禁校验。每个 JSON 文件均不含钱包，可直接在 RigeOS 网页控制台通过 **飞行表 → 从剪贴板导入** 粘贴使用。

- **InnovPool（`innovpool.com`）**：按区域分为 **HK（亚洲）** 与 **EU（欧洲）**，并严格按 **`fast-*` 低延迟节点在前、高防节点在后** 排序，全部使用 `stratum+ssl://`。覆盖 InnovPool 全部 GPU / CPU 币种（`PROX`、`NEB`、`QUAN`、`NOID`、`MCA`、`Z0`、`TRAI`、`ZMR`、`XLS`）。（纯 ASIC 币种如 Pauli/HGN 不适用 Linux 矿机飞行表。）
- **外部矿池**：Pearl（`PRL` / `PEARL`）支持 [Pearl Fortune](https://pearlfortune.org/)、[Kryptex](https://pool.kryptex.com/)、[Peryn](https://peryn.ai/mine) 与 [F2Pool](https://www.f2pool.com/coin/pearl)；Quantus（`QUAN`）支持 [InnovPool](https://quan.innovpool.com/)、[Pearl Fortune](https://pearlfortune.org/) 与 [Kryptex](https://pool.kryptex.com/)。
- **SSL / TLS 说明**：支持 TLS 的矿池均默认配置 `stratum+ssl://`（Pearl Fortune Quantus 使用 `stratum+ssl-login://`）；F2Pool Pearl 使用官方 TCP 端口（`stratum+tcp://pearl.f2pool.com:5500`）。如果你所在网络的明文连接不稳定，请使用 SSL。

| 目录 | 文件 | 币种 | 区域 / 矿池 | 矿工 | `algo` · `user_config` |
| --- | --- | --- | --- | --- | --- |
{zh_table}

### 使用方法

1. 进入对应币种的子文件夹，复制对应矿池与区域（`hk` 或 `eu`）JSON 文件的全部内容。
2. 打开 RigeOS 网页控制台，进入 **飞行表 → 从剪贴板导入**，粘贴 JSON 并解析。
3. 关联同币种钱包（`PEARL`、`QUAN`、`PROX`、`NEB`、`NOID`、`MCA`、`Z0`、`TRAI`、`ZMR` 或 `XLS`）；使用 F2Pool 挖 Pearl 时，请在钱包地址栏填写你的 F2Pool 账户名。
4. 保存飞行表并下发到 Linux 矿机。

### Linux 矿工包说明

所有 `install_url` 均直连矿工官方 GitHub Release `.tar.gz` 安装包（不附加任何第三方镜像）：

- **pfminer（`pearlfortune`）**：[pearlfortune/pearl-miner](https://github.com/pearlfortune/pearl-miner/releases/latest)（`v{MINERS['pfminer']['software_version']}`），支持 `PEARL`（`PRL`）与 `QUAN`（`QTC`），支持多服务器逗号分隔 `--proxy` 故障切换与 SOCKS5 代理（`--socks5`）。
- **INVminer（`invminer`）**：[getrigeos/INVminer-Release](https://github.com/getrigeos/INVminer-Release/releases/latest)（`v{MINERS['INVminer']['software_version']}`），支持 `PROX`、`NEB`、`QUAN`、`NOID`、`MCA`、`Z0` 与 `TRAI`。
- **ForgeMiner（`ForgeMiner`）**：[0xHashRaptor/ForgeMiner](https://github.com/0xHashRaptor/ForgeMiner/releases/latest)（`v{MINERS['ForgeMiner']['software_version']}`），支持 `PEARL`、`PROX`、`NEB`、`QUAN` 与 `NOID`。
- **PeakMiner（`peakminer`）**：[peakminer/peakminer](https://github.com/peakminer/peakminer/releases/latest)（`v{MINERS['PeakMiner']['software_version']}`），支持 `PEARL`、`NEB`、`QUAN` 与 `NOID`。
- **SRBMiner-Multi（`srbminer_custom`）**：[doktor83/SRBMiner-Multi](https://github.com/doktor83/SRBMiner-Multi/releases/latest)（`{MINERS['SRBMiner-Multi']['software_version']}`），官方 Linux 包 `h-config.sh` 仅读取 `user_config`，RigeOS 下发时会自动替换其中的 `%WAL%` 与 `%WORKER_NAME%`。
- **onezerominer（`onezerominer`）**：[OneZeroMiner/onezerominer](https://github.com/OneZeroMiner/onezerominer/releases/latest)（`v{MINERS['onezerominer']['software_version']}`），支持 `PEARL` 与 `QUAN`。
- **xmrig-zmr（`xmrig-zmr`）**：[getrigeos/xmrig-zmr](https://github.com/getrigeos/xmrig-zmr/releases/latest)（`v{MINERS['xmrig-zmr']['software_version']}`），Zecnero（`ZMR`，`rx/zecnero2`）CPU 矿工。
- **xmrig-xls（`xmrig-xls`）**：[getrigeos/xmrig-xls](https://github.com/getrigeos/xmrig-xls/releases/latest)（`v{MINERS['xmrig-xls']['software_version']}`），Scruple（`XLS`，`rx/0`）CPU 矿工。

### 校验命令

```sh
python3 scripts/generate_flysheets.py --check
python3 scripts/verify_flysheets.py --check-urls --check-pools
python3 .github/scripts/bilingual_check.py README.md
```
"""


def desired_files():
    files = {}
    for coin, miner_key, pool_name, region, pool_lookup, _, _ in SHEETS:
        folder = DIR_COINS.get(coin, coin)
        obj = build_sheet(coin, miner_key, pool_name, region, pool_lookup)
        rel = f'{folder}/{obj["name"]}.json'
        files[rel] = render_json(obj)
    files['README.md'] = build_readme()
    return files


def existing_json_files():
    return sorted(
        p.relative_to(ROOT).as_posix()
        for p in ROOT.glob('*/*.linux.*.json')
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--check', action='store_true', help='Fail if generated files differ or stale JSONs exist')
    args = ap.parse_args()
    wanted = desired_files()

    if args.check:
        errors = []
        for rel, content in sorted(wanted.items()):
            path = ROOT / rel
            if not path.is_file() or path.read_text(encoding='utf-8') != content:
                errors.append(f'out of date: {rel}')
        for rel in existing_json_files():
            if rel not in wanted:
                errors.append(f'stale sheet: {rel}')
        if errors:
            for e in errors:
                print('GENERATE_CHECK FAIL:', e)
            sys.exit(1)
        print(f'GENERATE_CHECK PASSED ({len(wanted) - 1} sheets + README.md)')
        return

    # Remove stale JSONs first
    for rel in existing_json_files():
        if rel not in wanted:
            (ROOT / rel).unlink()

    for rel, content in sorted(wanted.items()):
        path = ROOT / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding='utf-8')
    print(f'Generated {len(wanted) - 1} Linux flight sheets + README.md')


if __name__ == '__main__':
    main()
