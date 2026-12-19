# rigeos-linux-flysheet

Official Linux flight sheets for [RigeOS](https://rigeos.com/), organized into subfolders by coin with the same structure and validation rules as [rigeos-win-flysheet](https://github.com/getrigeos/rigeos-win-client/tree/main/rigeos-win-flysheet). Each JSON file is wallet-free and can be pasted directly via **Flight Sheets → Import from clipboard** in the RigeOS Web Console.

- **InnovPool (`innovpool.com`)**: separated into **HK (Asia)** and **EU (Europe)** with **low-latency `fast-*` endpoints first and DDoS-protected endpoints as failover** over `stratum+ssl://`. Covers all GPU and CPU coins on InnovPool (`PROX`, `NEB`, `QUAN`, `NOID`, `MCA`, `Z0`, `TRAI`, `ZMR`, `XLS`). (ASIC-only coins such as Pauli/HGN are not applicable to Linux rig flight sheets.)
- **External pools**: Pearl (`PRL` / `PEARL`) on [Pearl Fortune](https://pearlfortune.org/), [Kryptex](https://pool.kryptex.com/), [Peryn](https://peryn.ai/mine), and [F2Pool](https://www.f2pool.com/coin/pearl); Quantus (`QUAN`) on [InnovPool](https://quan.innovpool.com/), [Pearl Fortune](https://pearlfortune.org/), and [Kryptex](https://pool.kryptex.com/).
- **TLS / SSL**: All supported endpoints use `stratum+ssl://` (or `stratum+ssl-login://` for Pearl Fortune Quantus). F2Pool Pearl uses official TCP (`stratum+tcp://pearl.f2pool.com:5500`). If plaintext connections are unstable on your network, use SSL.

| Folder | File | Coin | Region / Pool | Miner | `algo` · `user_config` |
| --- | --- | --- | --- | --- | --- |
| [PRL](PRL) | [PRL.pfminer.pearlfortune.linux.2.4.8.json](PRL/PRL.pfminer.pearlfortune.linux.2.4.8.json) | PEARL | [Pearl Fortune](https://pearlfortune.org/) (0% fee) | pfminer 2.4.8 | `pearlhash` |
| [PRL](PRL) | [PRL.pfminer.kryptex.linux.2.4.8.json](PRL/PRL.pfminer.kryptex.linux.2.4.8.json) | PEARL | [Kryptex](https://pool.kryptex.com/) | pfminer 2.4.8 | `pearlhash` |
| [PRL](PRL) | [PRL.pfminer.peryn.linux.2.4.8.json](PRL/PRL.pfminer.peryn.linux.2.4.8.json) | PEARL | [Peryn](https://peryn.ai/mine) | pfminer 2.4.8 | `pearlhash` |
| [PRL](PRL) | [PRL.pfminer.f2pool.linux.2.4.8.json](PRL/PRL.pfminer.f2pool.linux.2.4.8.json) | PEARL | [F2Pool](https://www.f2pool.com/coin/pearl) (TCP, enter F2Pool account name as wallet) | pfminer 2.4.8 | `pearlhash` |
| [PRL](PRL) | [PRL.onezerominer.pearlfortune.linux.1.8.7.json](PRL/PRL.onezerominer.pearlfortune.linux.1.8.7.json) | PEARL | [Pearl Fortune](https://pearlfortune.org/) (`:8888`) | onezerominer 1.8.7 | `pearlhash` |
| [PRL](PRL) | [PRL.onezerominer.kryptex.linux.1.8.7.json](PRL/PRL.onezerominer.kryptex.linux.1.8.7.json) | PEARL | [Kryptex](https://pool.kryptex.com/) | onezerominer 1.8.7 | `pearlhash` |
| [PRL](PRL) | [PRL.onezerominer.peryn.linux.1.8.7.json](PRL/PRL.onezerominer.peryn.linux.1.8.7.json) | PEARL | [Peryn](https://peryn.ai/mine) | onezerominer 1.8.7 | `pearlhash` |
| [PRL](PRL) | [PRL.SRBMiner-Multi.pearlfortune.linux.3.9.8.json](PRL/PRL.SRBMiner-Multi.pearlfortune.linux.3.9.8.json) | PEARL | [Pearl Fortune](https://pearlfortune.org/) (`:8888`) | SRBMiner-Multi 3.9.8 | `pearlhash` · full CLI in `user_config` |
| [PRL](PRL) | [PRL.SRBMiner-Multi.kryptex.linux.3.9.8.json](PRL/PRL.SRBMiner-Multi.kryptex.linux.3.9.8.json) | PEARL | [Kryptex](https://pool.kryptex.com/) | SRBMiner-Multi 3.9.8 | `pearlhash` · full CLI in `user_config` |
| [PRL](PRL) | [PRL.SRBMiner-Multi.peryn.linux.3.9.8.json](PRL/PRL.SRBMiner-Multi.peryn.linux.3.9.8.json) | PEARL | [Peryn](https://peryn.ai/mine) | SRBMiner-Multi 3.9.8 | `pearlhash` · full CLI in `user_config` |
| [PRL](PRL) | [PRL.PeakMiner.pearlfortune.linux.2.22.6.json](PRL/PRL.PeakMiner.pearlfortune.linux.2.22.6.json) | PEARL | [Pearl Fortune](https://pearlfortune.org/) (`:8888`) | PeakMiner 2.22.6 | `pearlhash` |
| [PRL](PRL) | [PRL.PeakMiner.kryptex.linux.2.22.6.json](PRL/PRL.PeakMiner.kryptex.linux.2.22.6.json) | PEARL | [Kryptex](https://pool.kryptex.com/) | PeakMiner 2.22.6 | `pearlhash` |
| [PRL](PRL) | [PRL.PeakMiner.peryn.linux.2.22.6.json](PRL/PRL.PeakMiner.peryn.linux.2.22.6.json) | PEARL | [Peryn](https://peryn.ai/mine) | PeakMiner 2.22.6 | `pearlhash` |
| [PRL](PRL) | [PRL.ForgeMiner.pearlfortune.linux.2.2.0.json](PRL/PRL.ForgeMiner.pearlfortune.linux.2.2.0.json) | PEARL | [Pearl Fortune](https://pearlfortune.org/) (`:8888`) | ForgeMiner 2.2.0 | `pearlhash` · `--algorithm pearlhash` |
| [PRL](PRL) | [PRL.ForgeMiner.kryptex.linux.2.2.0.json](PRL/PRL.ForgeMiner.kryptex.linux.2.2.0.json) | PEARL | [Kryptex](https://pool.kryptex.com/) | ForgeMiner 2.2.0 | `pearlhash` · `--algorithm pearlhash` |
| [PRL](PRL) | [PRL.ForgeMiner.peryn.linux.2.2.0.json](PRL/PRL.ForgeMiner.peryn.linux.2.2.0.json) | PEARL | [Peryn](https://peryn.ai/mine) | ForgeMiner 2.2.0 | `pearlhash` · `--algorithm pearlhash` |
| [QUAN](QUAN) | [QUAN.pfminer.pearlfortune.linux.2.4.8.json](QUAN/QUAN.pfminer.pearlfortune.linux.2.4.8.json) | QUAN | [Pearl Fortune](https://pearlfortune.org/) (0% Miner Fee, `stratum+ssl-login://`) | pfminer 2.4.8 | `quantus` |
| [QUAN](QUAN) | [QUAN.pfminer.kryptex.linux.2.4.8.json](QUAN/QUAN.pfminer.kryptex.linux.2.4.8.json) | QUAN | [Kryptex](https://pool.kryptex.com/) | pfminer 2.4.8 | `quantus` |
| [QUAN](QUAN) | [QUAN.pfminer.innovlab.linux.hk.2.4.8.json](QUAN/QUAN.pfminer.innovlab.linux.hk.2.4.8.json) | QUAN | HK · [InnovPool](https://quan.innovpool.com/) (`fast` → DDoS) | pfminer 2.4.8 | `quantus` |
| [QUAN](QUAN) | [QUAN.pfminer.innovlab.linux.eu.2.4.8.json](QUAN/QUAN.pfminer.innovlab.linux.eu.2.4.8.json) | QUAN | EU · [InnovPool](https://quan.innovpool.com/) (`fast` → DDoS) | pfminer 2.4.8 | `quantus` |
| [QUAN](QUAN) | [QUAN.INVminer.innovlab.linux.hk.2.3.0.12.json](QUAN/QUAN.INVminer.innovlab.linux.hk.2.3.0.12.json) | QUAN | HK · [InnovPool](https://quan.innovpool.com/) (`fast` → DDoS) | INVminer 2.3.0.12 | `quan` · `--coin quan` |
| [QUAN](QUAN) | [QUAN.INVminer.innovlab.linux.eu.2.3.0.12.json](QUAN/QUAN.INVminer.innovlab.linux.eu.2.3.0.12.json) | QUAN | EU · [InnovPool](https://quan.innovpool.com/) (`fast` → DDoS) | INVminer 2.3.0.12 | `quan` · `--coin quan` |
| [QUAN](QUAN) | [QUAN.INVminer.kryptex.linux.2.3.0.12.json](QUAN/QUAN.INVminer.kryptex.linux.2.3.0.12.json) | QUAN | [Kryptex](https://pool.kryptex.com/) | INVminer 2.3.0.12 | `quan` · `--coin quan` |
| [QUAN](QUAN) | [QUAN.onezerominer.innovlab.linux.hk.1.8.7.json](QUAN/QUAN.onezerominer.innovlab.linux.hk.1.8.7.json) | QUAN | HK · [InnovPool](https://quan.innovpool.com/) (`fast` → DDoS) | onezerominer 1.8.7 | `quantus` |
| [QUAN](QUAN) | [QUAN.onezerominer.innovlab.linux.eu.1.8.7.json](QUAN/QUAN.onezerominer.innovlab.linux.eu.1.8.7.json) | QUAN | EU · [InnovPool](https://quan.innovpool.com/) (`fast` → DDoS) | onezerominer 1.8.7 | `quantus` |
| [QUAN](QUAN) | [QUAN.onezerominer.kryptex.linux.1.8.7.json](QUAN/QUAN.onezerominer.kryptex.linux.1.8.7.json) | QUAN | [Kryptex](https://pool.kryptex.com/) | onezerominer 1.8.7 | `quantus` |
| [QUAN](QUAN) | [QUAN.SRBMiner-Multi.innovlab.linux.hk.3.9.8.json](QUAN/QUAN.SRBMiner-Multi.innovlab.linux.hk.3.9.8.json) | QUAN | HK · [InnovPool](https://quan.innovpool.com/) (`fast` → DDoS) | SRBMiner-Multi 3.9.8 | `quantus` · full CLI in `user_config` |
| [QUAN](QUAN) | [QUAN.SRBMiner-Multi.innovlab.linux.eu.3.9.8.json](QUAN/QUAN.SRBMiner-Multi.innovlab.linux.eu.3.9.8.json) | QUAN | EU · [InnovPool](https://quan.innovpool.com/) (`fast` → DDoS) | SRBMiner-Multi 3.9.8 | `quantus` · full CLI in `user_config` |
| [QUAN](QUAN) | [QUAN.SRBMiner-Multi.kryptex.linux.3.9.8.json](QUAN/QUAN.SRBMiner-Multi.kryptex.linux.3.9.8.json) | QUAN | [Kryptex](https://pool.kryptex.com/) | SRBMiner-Multi 3.9.8 | `quantus` · full CLI in `user_config` |
| [QUAN](QUAN) | [QUAN.PeakMiner.innovlab.linux.hk.2.22.6.json](QUAN/QUAN.PeakMiner.innovlab.linux.hk.2.22.6.json) | QUAN | HK · [InnovPool](https://quan.innovpool.com/) (`fast` → DDoS) | PeakMiner 2.22.6 | `quantus` |
| [QUAN](QUAN) | [QUAN.PeakMiner.innovlab.linux.eu.2.22.6.json](QUAN/QUAN.PeakMiner.innovlab.linux.eu.2.22.6.json) | QUAN | EU · [InnovPool](https://quan.innovpool.com/) (`fast` → DDoS) | PeakMiner 2.22.6 | `quantus` |
| [QUAN](QUAN) | [QUAN.PeakMiner.kryptex.linux.2.22.6.json](QUAN/QUAN.PeakMiner.kryptex.linux.2.22.6.json) | QUAN | [Kryptex](https://pool.kryptex.com/) | PeakMiner 2.22.6 | `quantus` |
| [QUAN](QUAN) | [QUAN.ForgeMiner.innovlab.linux.hk.2.2.0.json](QUAN/QUAN.ForgeMiner.innovlab.linux.hk.2.2.0.json) | QUAN | HK · [InnovPool](https://quan.innovpool.com/) (`fast` → DDoS) | ForgeMiner 2.2.0 | `quantus` · `--algorithm quantus` |
| [QUAN](QUAN) | [QUAN.ForgeMiner.innovlab.linux.eu.2.2.0.json](QUAN/QUAN.ForgeMiner.innovlab.linux.eu.2.2.0.json) | QUAN | EU · [InnovPool](https://quan.innovpool.com/) (`fast` → DDoS) | ForgeMiner 2.2.0 | `quantus` · `--algorithm quantus` |
| [QUAN](QUAN) | [QUAN.ForgeMiner.kryptex.linux.2.2.0.json](QUAN/QUAN.ForgeMiner.kryptex.linux.2.2.0.json) | QUAN | [Kryptex](https://pool.kryptex.com/) | ForgeMiner 2.2.0 | `quantus` · `--algorithm quantus` |
| [PROX](PROX) | [PROX.INVminer.innovlab.linux.hk.2.3.0.12.json](PROX/PROX.INVminer.innovlab.linux.hk.2.3.0.12.json) | PROX | HK · [InnovPool](https://prox.innovpool.com/) (`fast` → DDoS) | INVminer 2.3.0.12 | `proxima` · `--coin proxima --pool-failover-mode primary` |
| [PROX](PROX) | [PROX.INVminer.innovlab.linux.eu.2.3.0.12.json](PROX/PROX.INVminer.innovlab.linux.eu.2.3.0.12.json) | PROX | EU · [InnovPool](https://prox.innovpool.com/) (`fast` → DDoS) | INVminer 2.3.0.12 | `proxima` · `--coin proxima --pool-failover-mode primary` |
| [PROX](PROX) | [PROX.ForgeMiner.innovlab.linux.hk.2.2.0.json](PROX/PROX.ForgeMiner.innovlab.linux.hk.2.2.0.json) | PROX | HK · [InnovPool](https://prox.innovpool.com/) (`fast` → DDoS) | ForgeMiner 2.2.0 | `prox` · `--algorithm prox` |
| [PROX](PROX) | [PROX.ForgeMiner.innovlab.linux.eu.2.2.0.json](PROX/PROX.ForgeMiner.innovlab.linux.eu.2.2.0.json) | PROX | EU · [InnovPool](https://prox.innovpool.com/) (`fast` → DDoS) | ForgeMiner 2.2.0 | `prox` · `--algorithm prox` |
| [NEB](NEB) | [NEB.INVminer.innovlab.linux.hk.2.3.0.12.json](NEB/NEB.INVminer.innovlab.linux.hk.2.3.0.12.json) | NEB | HK · [InnovPool](https://neb.innovpool.com/) (`fast` → DDoS) | INVminer 2.3.0.12 | `neb` · `--coin neb --pool-failover-mode primary` |
| [NEB](NEB) | [NEB.INVminer.innovlab.linux.eu.2.3.0.12.json](NEB/NEB.INVminer.innovlab.linux.eu.2.3.0.12.json) | NEB | EU · [InnovPool](https://neb.innovpool.com/) (`fast` → DDoS) | INVminer 2.3.0.12 | `neb` · `--coin neb --pool-failover-mode primary` |
| [NEB](NEB) | [NEB.ForgeMiner.innovlab.linux.hk.2.2.0.json](NEB/NEB.ForgeMiner.innovlab.linux.hk.2.2.0.json) | NEB | HK · [InnovPool](https://neb.innovpool.com/) (`fast` → DDoS) | ForgeMiner 2.2.0 | `neb` · `--algorithm neb` |
| [NEB](NEB) | [NEB.ForgeMiner.innovlab.linux.eu.2.2.0.json](NEB/NEB.ForgeMiner.innovlab.linux.eu.2.2.0.json) | NEB | EU · [InnovPool](https://neb.innovpool.com/) (`fast` → DDoS) | ForgeMiner 2.2.0 | `neb` · `--algorithm neb` |
| [NEB](NEB) | [NEB.PeakMiner.innovlab.linux.hk.2.22.6.json](NEB/NEB.PeakMiner.innovlab.linux.hk.2.22.6.json) | NEB | HK · [InnovPool](https://neb.innovpool.com/) (`fast` → DDoS) | PeakMiner 2.22.6 | `neb` |
| [NEB](NEB) | [NEB.PeakMiner.innovlab.linux.eu.2.22.6.json](NEB/NEB.PeakMiner.innovlab.linux.eu.2.22.6.json) | NEB | EU · [InnovPool](https://neb.innovpool.com/) (`fast` → DDoS) | PeakMiner 2.22.6 | `neb` |
| [NEB](NEB) | [NEB.SRBMiner-Multi.innovlab.linux.hk.3.9.8.json](NEB/NEB.SRBMiner-Multi.innovlab.linux.hk.3.9.8.json) | NEB | HK · [InnovPool](https://neb.innovpool.com/) (`fast` → DDoS) | SRBMiner-Multi 3.9.8 | `neb` · full CLI in `user_config` |
| [NEB](NEB) | [NEB.SRBMiner-Multi.innovlab.linux.eu.3.9.8.json](NEB/NEB.SRBMiner-Multi.innovlab.linux.eu.3.9.8.json) | NEB | EU · [InnovPool](https://neb.innovpool.com/) (`fast` → DDoS) | SRBMiner-Multi 3.9.8 | `neb` · full CLI in `user_config` |
| [NOID](NOID) | [NOID.INVminer.innovlab.linux.hk.2.3.0.12.json](NOID/NOID.INVminer.innovlab.linux.hk.2.3.0.12.json) | NOID | HK · [InnovPool](https://noid.innovpool.com/) (`fast` → DDoS) | INVminer 2.3.0.12 | `noid` · `--coin noid --pool-failover-mode primary` |
| [NOID](NOID) | [NOID.INVminer.innovlab.linux.eu.2.3.0.12.json](NOID/NOID.INVminer.innovlab.linux.eu.2.3.0.12.json) | NOID | EU · [InnovPool](https://noid.innovpool.com/) (`fast` → DDoS) | INVminer 2.3.0.12 | `noid` · `--coin noid --pool-failover-mode primary` |
| [NOID](NOID) | [NOID.ForgeMiner.innovlab.linux.hk.2.2.0.json](NOID/NOID.ForgeMiner.innovlab.linux.hk.2.2.0.json) | NOID | HK · [InnovPool](https://noid.innovpool.com/) (`fast` → DDoS) | ForgeMiner 2.2.0 | `noid` · `--algorithm noid` |
| [NOID](NOID) | [NOID.ForgeMiner.innovlab.linux.eu.2.2.0.json](NOID/NOID.ForgeMiner.innovlab.linux.eu.2.2.0.json) | NOID | EU · [InnovPool](https://noid.innovpool.com/) (`fast` → DDoS) | ForgeMiner 2.2.0 | `noid` · `--algorithm noid` |
| [NOID](NOID) | [NOID.PeakMiner.innovlab.linux.hk.2.22.6.json](NOID/NOID.PeakMiner.innovlab.linux.hk.2.22.6.json) | NOID | HK · [InnovPool](https://noid.innovpool.com/) (`fast` → DDoS) | PeakMiner 2.22.6 | `parano1d` |
| [NOID](NOID) | [NOID.PeakMiner.innovlab.linux.eu.2.22.6.json](NOID/NOID.PeakMiner.innovlab.linux.eu.2.22.6.json) | NOID | EU · [InnovPool](https://noid.innovpool.com/) (`fast` → DDoS) | PeakMiner 2.22.6 | `parano1d` |
| [NOID](NOID) | [NOID.SRBMiner-Multi.innovlab.linux.hk.3.9.8.json](NOID/NOID.SRBMiner-Multi.innovlab.linux.hk.3.9.8.json) | NOID | HK · [InnovPool](https://noid.innovpool.com/) (`fast` → DDoS) | SRBMiner-Multi 3.9.8 | `noid` · full CLI in `user_config` |
| [NOID](NOID) | [NOID.SRBMiner-Multi.innovlab.linux.eu.3.9.8.json](NOID/NOID.SRBMiner-Multi.innovlab.linux.eu.3.9.8.json) | NOID | EU · [InnovPool](https://noid.innovpool.com/) (`fast` → DDoS) | SRBMiner-Multi 3.9.8 | `noid` · full CLI in `user_config` |
| [MCA](MCA) | [MCA.INVminer.innovlab.linux.hk.2.3.0.12.json](MCA/MCA.INVminer.innovlab.linux.hk.2.3.0.12.json) | MCA | HK · [InnovPool](https://mca.innovpool.com/) (`fast` → DDoS) | INVminer 2.3.0.12 | `mca` · `--coin mca` |
| [MCA](MCA) | [MCA.INVminer.innovlab.linux.eu.2.3.0.12.json](MCA/MCA.INVminer.innovlab.linux.eu.2.3.0.12.json) | MCA | EU · [InnovPool](https://mca.innovpool.com/) (`fast` → DDoS) | INVminer 2.3.0.12 | `mca` · `--coin mca` |
| [Z0](Z0) | [Z0.INVminer.innovlab.linux.hk.2.3.0.12.json](Z0/Z0.INVminer.innovlab.linux.hk.2.3.0.12.json) | Z0 | HK · [InnovPool](https://z0.innovpool.com/) (`fast` → DDoS) | INVminer 2.3.0.12 | `z0` · `--coin z0` |
| [Z0](Z0) | [Z0.INVminer.innovlab.linux.eu.2.3.0.12.json](Z0/Z0.INVminer.innovlab.linux.eu.2.3.0.12.json) | Z0 | EU · [InnovPool](https://z0.innovpool.com/) (`fast` → DDoS) | INVminer 2.3.0.12 | `z0` · `--coin z0` |
| [TRAI](TRAI) | [TRAI.INVminer.innovlab.linux.hk.2.3.0.12.json](TRAI/TRAI.INVminer.innovlab.linux.hk.2.3.0.12.json) | TRAI | HK · [InnovPool](https://trai.innovpool.com/) (`fast` → DDoS) | INVminer 2.3.0.12 | `trai` · `--coin trai` |
| [TRAI](TRAI) | [TRAI.INVminer.innovlab.linux.eu.2.3.0.12.json](TRAI/TRAI.INVminer.innovlab.linux.eu.2.3.0.12.json) | TRAI | EU · [InnovPool](https://trai.innovpool.com/) (`fast` → DDoS) | INVminer 2.3.0.12 | `trai` · `--coin trai` |
| [ZMR](ZMR) | [ZMR.xmrig-zmr.innovlab.linux.hk.6.26.0-zmr.1.json](ZMR/ZMR.xmrig-zmr.innovlab.linux.hk.6.26.0-zmr.1.json) | ZMR | HK · [InnovPool](https://zmr.innovpool.com/) (`fast` → DDoS, CPU) | xmrig-zmr 6.26.0-zmr.1 | `rx/zecnero2` |
| [ZMR](ZMR) | [ZMR.xmrig-zmr.innovlab.linux.eu.6.26.0-zmr.1.json](ZMR/ZMR.xmrig-zmr.innovlab.linux.eu.6.26.0-zmr.1.json) | ZMR | EU · [InnovPool](https://zmr.innovpool.com/) (`fast` → DDoS, CPU) | xmrig-zmr 6.26.0-zmr.1 | `rx/zecnero2` |
| [XLS](XLS) | [XLS.xmrig-xls.innovlab.linux.hk.6.27.0-xls.3.json](XLS/XLS.xmrig-xls.innovlab.linux.hk.6.27.0-xls.3.json) | XLS | HK · [InnovPool](https://xls.innovpool.com/) (`fast` → DDoS, CPU) | xmrig-xls 6.27.0-xls.3 | `rx/0` |
| [XLS](XLS) | [XLS.xmrig-xls.innovlab.linux.eu.6.27.0-xls.3.json](XLS/XLS.xmrig-xls.innovlab.linux.eu.6.27.0-xls.3.json) | XLS | EU · [InnovPool](https://xls.innovpool.com/) (`fast` → DDoS, CPU) | xmrig-xls 6.27.0-xls.3 | `rx/0` |

## Usage

1. Open the coin subfolder and copy the full JSON content for your pool and region (`hk` or `eu`).
2. In the RigeOS Web Console, go to **Flight Sheets → Import from clipboard**, paste the JSON, and click **Parse**.
3. Bind a wallet of the matching coin (`PEARL`, `QUAN`, `PROX`, `NEB`, `NOID`, `MCA`, `Z0`, `TRAI`, `ZMR`, or `XLS`). For F2Pool Pearl, enter your F2Pool account name in the wallet address field.
4. Save the flight sheet and dispatch it to your Linux rigs.

## Linux Miner Packages

Every `install_url` points directly to the miner author's official GitHub release `.tar.gz` package (no third-party mirrors):

- **pfminer (`pearlfortune`)**: [pearlfortune/pearl-miner](https://github.com/pearlfortune/pearl-miner/releases/latest) (`v2.4.8`). Supports `PEARL` (`PRL`) and `QUAN` (`QTC`), comma-separated multi-server `--proxy` failover, and SOCKS5 proxy (`--socks5`).
- **INVminer (`invminer`)**: [getrigeos/INVminer-Release](https://github.com/getrigeos/INVminer-Release/releases/latest) (`v2.3.0.12`). Supports `PROX`, `NEB`, `QUAN`, `NOID`, `MCA`, `Z0`, and `TRAI`.
- **ForgeMiner (`ForgeMiner`)**: [0xHashRaptor/ForgeMiner](https://github.com/0xHashRaptor/ForgeMiner/releases/latest) (`v2.2.0`). Supports `PEARL`, `PROX`, `NEB`, `QUAN`, and `NOID`.
- **PeakMiner (`peakminer`)**: [peakminer/peakminer](https://github.com/peakminer/peakminer/releases/latest) (`v2.22.6`). Supports `PEARL`, `NEB`, `QUAN`, and `NOID`.
- **SRBMiner-Multi (`srbminer_custom`)**: [doktor83/SRBMiner-Multi](https://github.com/doktor83/SRBMiner-Multi/releases/latest) (`3.9.8`). Official Linux `h-config.sh` reads all arguments from `user_config`; RigeOS expands `%WAL%` and `%WORKER_NAME%` automatically before dispatch.
- **onezerominer (`onezerominer`)**: [OneZeroMiner/onezerominer](https://github.com/OneZeroMiner/onezerominer/releases/latest) (`v1.8.7`). Supports `PEARL` and `QUAN`.
- **xmrig-zmr (`xmrig-zmr`)**: [getrigeos/xmrig-zmr](https://github.com/getrigeos/xmrig-zmr/releases/latest) (`v6.26.0-zmr.1`). CPU miner for Zecnero (`ZMR`, `rx/zecnero2`).
- **xmrig-xls (`xmrig-xls`)**: [getrigeos/xmrig-xls](https://github.com/getrigeos/xmrig-xls/releases/latest) (`v6.27.0-xls.3`). CPU miner for Scruple (`XLS`, `rx/0`).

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
| [PRL](PRL) | [PRL.pfminer.pearlfortune.linux.2.4.8.json](PRL/PRL.pfminer.pearlfortune.linux.2.4.8.json) | PEARL | [Pearl Fortune](https://pearlfortune.org/)（0% 抽水） | pfminer 2.4.8 | `pearlhash` |
| [PRL](PRL) | [PRL.pfminer.kryptex.linux.2.4.8.json](PRL/PRL.pfminer.kryptex.linux.2.4.8.json) | PEARL | [Kryptex](https://pool.kryptex.com/) | pfminer 2.4.8 | `pearlhash` |
| [PRL](PRL) | [PRL.pfminer.peryn.linux.2.4.8.json](PRL/PRL.pfminer.peryn.linux.2.4.8.json) | PEARL | [Peryn](https://peryn.ai/mine) | pfminer 2.4.8 | `pearlhash` |
| [PRL](PRL) | [PRL.pfminer.f2pool.linux.2.4.8.json](PRL/PRL.pfminer.f2pool.linux.2.4.8.json) | PEARL | [F2Pool](https://www.f2pool.com/coin/pearl)（TCP，钱包栏填写 F2Pool 账户名） | pfminer 2.4.8 | `pearlhash` |
| [PRL](PRL) | [PRL.onezerominer.pearlfortune.linux.1.8.7.json](PRL/PRL.onezerominer.pearlfortune.linux.1.8.7.json) | PEARL | [Pearl Fortune](https://pearlfortune.org/)（`:8888`） | onezerominer 1.8.7 | `pearlhash` |
| [PRL](PRL) | [PRL.onezerominer.kryptex.linux.1.8.7.json](PRL/PRL.onezerominer.kryptex.linux.1.8.7.json) | PEARL | [Kryptex](https://pool.kryptex.com/) | onezerominer 1.8.7 | `pearlhash` |
| [PRL](PRL) | [PRL.onezerominer.peryn.linux.1.8.7.json](PRL/PRL.onezerominer.peryn.linux.1.8.7.json) | PEARL | [Peryn](https://peryn.ai/mine) | onezerominer 1.8.7 | `pearlhash` |
| [PRL](PRL) | [PRL.SRBMiner-Multi.pearlfortune.linux.3.9.8.json](PRL/PRL.SRBMiner-Multi.pearlfortune.linux.3.9.8.json) | PEARL | [Pearl Fortune](https://pearlfortune.org/)（`:8888`） | SRBMiner-Multi 3.9.8 | `pearlhash` · 完整参数写入 `user_config` |
| [PRL](PRL) | [PRL.SRBMiner-Multi.kryptex.linux.3.9.8.json](PRL/PRL.SRBMiner-Multi.kryptex.linux.3.9.8.json) | PEARL | [Kryptex](https://pool.kryptex.com/) | SRBMiner-Multi 3.9.8 | `pearlhash` · 完整参数写入 `user_config` |
| [PRL](PRL) | [PRL.SRBMiner-Multi.peryn.linux.3.9.8.json](PRL/PRL.SRBMiner-Multi.peryn.linux.3.9.8.json) | PEARL | [Peryn](https://peryn.ai/mine) | SRBMiner-Multi 3.9.8 | `pearlhash` · 完整参数写入 `user_config` |
| [PRL](PRL) | [PRL.PeakMiner.pearlfortune.linux.2.22.6.json](PRL/PRL.PeakMiner.pearlfortune.linux.2.22.6.json) | PEARL | [Pearl Fortune](https://pearlfortune.org/)（`:8888`） | PeakMiner 2.22.6 | `pearlhash` |
| [PRL](PRL) | [PRL.PeakMiner.kryptex.linux.2.22.6.json](PRL/PRL.PeakMiner.kryptex.linux.2.22.6.json) | PEARL | [Kryptex](https://pool.kryptex.com/) | PeakMiner 2.22.6 | `pearlhash` |
| [PRL](PRL) | [PRL.PeakMiner.peryn.linux.2.22.6.json](PRL/PRL.PeakMiner.peryn.linux.2.22.6.json) | PEARL | [Peryn](https://peryn.ai/mine) | PeakMiner 2.22.6 | `pearlhash` |
| [PRL](PRL) | [PRL.ForgeMiner.pearlfortune.linux.2.2.0.json](PRL/PRL.ForgeMiner.pearlfortune.linux.2.2.0.json) | PEARL | [Pearl Fortune](https://pearlfortune.org/)（`:8888`） | ForgeMiner 2.2.0 | `pearlhash` · `--algorithm pearlhash` |
| [PRL](PRL) | [PRL.ForgeMiner.kryptex.linux.2.2.0.json](PRL/PRL.ForgeMiner.kryptex.linux.2.2.0.json) | PEARL | [Kryptex](https://pool.kryptex.com/) | ForgeMiner 2.2.0 | `pearlhash` · `--algorithm pearlhash` |
| [PRL](PRL) | [PRL.ForgeMiner.peryn.linux.2.2.0.json](PRL/PRL.ForgeMiner.peryn.linux.2.2.0.json) | PEARL | [Peryn](https://peryn.ai/mine) | ForgeMiner 2.2.0 | `pearlhash` · `--algorithm pearlhash` |
| [QUAN](QUAN) | [QUAN.pfminer.pearlfortune.linux.2.4.8.json](QUAN/QUAN.pfminer.pearlfortune.linux.2.4.8.json) | QUAN | [Pearl Fortune](https://pearlfortune.org/)（PF 池免费 0% 抽水，`stratum+ssl-login://`） | pfminer 2.4.8 | `quantus` |
| [QUAN](QUAN) | [QUAN.pfminer.kryptex.linux.2.4.8.json](QUAN/QUAN.pfminer.kryptex.linux.2.4.8.json) | QUAN | [Kryptex](https://pool.kryptex.com/) | pfminer 2.4.8 | `quantus` |
| [QUAN](QUAN) | [QUAN.pfminer.innovlab.linux.hk.2.4.8.json](QUAN/QUAN.pfminer.innovlab.linux.hk.2.4.8.json) | QUAN | HK · [InnovPool](https://quan.innovpool.com/)（`fast` → 高防） | pfminer 2.4.8 | `quantus` |
| [QUAN](QUAN) | [QUAN.pfminer.innovlab.linux.eu.2.4.8.json](QUAN/QUAN.pfminer.innovlab.linux.eu.2.4.8.json) | QUAN | EU · [InnovPool](https://quan.innovpool.com/)（`fast` → 高防） | pfminer 2.4.8 | `quantus` |
| [QUAN](QUAN) | [QUAN.INVminer.innovlab.linux.hk.2.3.0.12.json](QUAN/QUAN.INVminer.innovlab.linux.hk.2.3.0.12.json) | QUAN | HK · [InnovPool](https://quan.innovpool.com/)（`fast` → 高防） | INVminer 2.3.0.12 | `quan` · `--coin quan` |
| [QUAN](QUAN) | [QUAN.INVminer.innovlab.linux.eu.2.3.0.12.json](QUAN/QUAN.INVminer.innovlab.linux.eu.2.3.0.12.json) | QUAN | EU · [InnovPool](https://quan.innovpool.com/)（`fast` → 高防） | INVminer 2.3.0.12 | `quan` · `--coin quan` |
| [QUAN](QUAN) | [QUAN.INVminer.kryptex.linux.2.3.0.12.json](QUAN/QUAN.INVminer.kryptex.linux.2.3.0.12.json) | QUAN | [Kryptex](https://pool.kryptex.com/) | INVminer 2.3.0.12 | `quan` · `--coin quan` |
| [QUAN](QUAN) | [QUAN.onezerominer.innovlab.linux.hk.1.8.7.json](QUAN/QUAN.onezerominer.innovlab.linux.hk.1.8.7.json) | QUAN | HK · [InnovPool](https://quan.innovpool.com/)（`fast` → 高防） | onezerominer 1.8.7 | `quantus` |
| [QUAN](QUAN) | [QUAN.onezerominer.innovlab.linux.eu.1.8.7.json](QUAN/QUAN.onezerominer.innovlab.linux.eu.1.8.7.json) | QUAN | EU · [InnovPool](https://quan.innovpool.com/)（`fast` → 高防） | onezerominer 1.8.7 | `quantus` |
| [QUAN](QUAN) | [QUAN.onezerominer.kryptex.linux.1.8.7.json](QUAN/QUAN.onezerominer.kryptex.linux.1.8.7.json) | QUAN | [Kryptex](https://pool.kryptex.com/) | onezerominer 1.8.7 | `quantus` |
| [QUAN](QUAN) | [QUAN.SRBMiner-Multi.innovlab.linux.hk.3.9.8.json](QUAN/QUAN.SRBMiner-Multi.innovlab.linux.hk.3.9.8.json) | QUAN | HK · [InnovPool](https://quan.innovpool.com/)（`fast` → 高防） | SRBMiner-Multi 3.9.8 | `quantus` · 完整参数写入 `user_config` |
| [QUAN](QUAN) | [QUAN.SRBMiner-Multi.innovlab.linux.eu.3.9.8.json](QUAN/QUAN.SRBMiner-Multi.innovlab.linux.eu.3.9.8.json) | QUAN | EU · [InnovPool](https://quan.innovpool.com/)（`fast` → 高防） | SRBMiner-Multi 3.9.8 | `quantus` · 完整参数写入 `user_config` |
| [QUAN](QUAN) | [QUAN.SRBMiner-Multi.kryptex.linux.3.9.8.json](QUAN/QUAN.SRBMiner-Multi.kryptex.linux.3.9.8.json) | QUAN | [Kryptex](https://pool.kryptex.com/) | SRBMiner-Multi 3.9.8 | `quantus` · 完整参数写入 `user_config` |
| [QUAN](QUAN) | [QUAN.PeakMiner.innovlab.linux.hk.2.22.6.json](QUAN/QUAN.PeakMiner.innovlab.linux.hk.2.22.6.json) | QUAN | HK · [InnovPool](https://quan.innovpool.com/)（`fast` → 高防） | PeakMiner 2.22.6 | `quantus` |
| [QUAN](QUAN) | [QUAN.PeakMiner.innovlab.linux.eu.2.22.6.json](QUAN/QUAN.PeakMiner.innovlab.linux.eu.2.22.6.json) | QUAN | EU · [InnovPool](https://quan.innovpool.com/)（`fast` → 高防） | PeakMiner 2.22.6 | `quantus` |
| [QUAN](QUAN) | [QUAN.PeakMiner.kryptex.linux.2.22.6.json](QUAN/QUAN.PeakMiner.kryptex.linux.2.22.6.json) | QUAN | [Kryptex](https://pool.kryptex.com/) | PeakMiner 2.22.6 | `quantus` |
| [QUAN](QUAN) | [QUAN.ForgeMiner.innovlab.linux.hk.2.2.0.json](QUAN/QUAN.ForgeMiner.innovlab.linux.hk.2.2.0.json) | QUAN | HK · [InnovPool](https://quan.innovpool.com/)（`fast` → 高防） | ForgeMiner 2.2.0 | `quantus` · `--algorithm quantus` |
| [QUAN](QUAN) | [QUAN.ForgeMiner.innovlab.linux.eu.2.2.0.json](QUAN/QUAN.ForgeMiner.innovlab.linux.eu.2.2.0.json) | QUAN | EU · [InnovPool](https://quan.innovpool.com/)（`fast` → 高防） | ForgeMiner 2.2.0 | `quantus` · `--algorithm quantus` |
| [QUAN](QUAN) | [QUAN.ForgeMiner.kryptex.linux.2.2.0.json](QUAN/QUAN.ForgeMiner.kryptex.linux.2.2.0.json) | QUAN | [Kryptex](https://pool.kryptex.com/) | ForgeMiner 2.2.0 | `quantus` · `--algorithm quantus` |
| [PROX](PROX) | [PROX.INVminer.innovlab.linux.hk.2.3.0.12.json](PROX/PROX.INVminer.innovlab.linux.hk.2.3.0.12.json) | PROX | HK · [InnovPool](https://prox.innovpool.com/)（`fast` → 高防） | INVminer 2.3.0.12 | `proxima` · `--coin proxima --pool-failover-mode primary` |
| [PROX](PROX) | [PROX.INVminer.innovlab.linux.eu.2.3.0.12.json](PROX/PROX.INVminer.innovlab.linux.eu.2.3.0.12.json) | PROX | EU · [InnovPool](https://prox.innovpool.com/)（`fast` → 高防） | INVminer 2.3.0.12 | `proxima` · `--coin proxima --pool-failover-mode primary` |
| [PROX](PROX) | [PROX.ForgeMiner.innovlab.linux.hk.2.2.0.json](PROX/PROX.ForgeMiner.innovlab.linux.hk.2.2.0.json) | PROX | HK · [InnovPool](https://prox.innovpool.com/)（`fast` → 高防） | ForgeMiner 2.2.0 | `prox` · `--algorithm prox` |
| [PROX](PROX) | [PROX.ForgeMiner.innovlab.linux.eu.2.2.0.json](PROX/PROX.ForgeMiner.innovlab.linux.eu.2.2.0.json) | PROX | EU · [InnovPool](https://prox.innovpool.com/)（`fast` → 高防） | ForgeMiner 2.2.0 | `prox` · `--algorithm prox` |
| [NEB](NEB) | [NEB.INVminer.innovlab.linux.hk.2.3.0.12.json](NEB/NEB.INVminer.innovlab.linux.hk.2.3.0.12.json) | NEB | HK · [InnovPool](https://neb.innovpool.com/)（`fast` → 高防） | INVminer 2.3.0.12 | `neb` · `--coin neb --pool-failover-mode primary` |
| [NEB](NEB) | [NEB.INVminer.innovlab.linux.eu.2.3.0.12.json](NEB/NEB.INVminer.innovlab.linux.eu.2.3.0.12.json) | NEB | EU · [InnovPool](https://neb.innovpool.com/)（`fast` → 高防） | INVminer 2.3.0.12 | `neb` · `--coin neb --pool-failover-mode primary` |
| [NEB](NEB) | [NEB.ForgeMiner.innovlab.linux.hk.2.2.0.json](NEB/NEB.ForgeMiner.innovlab.linux.hk.2.2.0.json) | NEB | HK · [InnovPool](https://neb.innovpool.com/)（`fast` → 高防） | ForgeMiner 2.2.0 | `neb` · `--algorithm neb` |
| [NEB](NEB) | [NEB.ForgeMiner.innovlab.linux.eu.2.2.0.json](NEB/NEB.ForgeMiner.innovlab.linux.eu.2.2.0.json) | NEB | EU · [InnovPool](https://neb.innovpool.com/)（`fast` → 高防） | ForgeMiner 2.2.0 | `neb` · `--algorithm neb` |
| [NEB](NEB) | [NEB.PeakMiner.innovlab.linux.hk.2.22.6.json](NEB/NEB.PeakMiner.innovlab.linux.hk.2.22.6.json) | NEB | HK · [InnovPool](https://neb.innovpool.com/)（`fast` → 高防） | PeakMiner 2.22.6 | `neb` |
| [NEB](NEB) | [NEB.PeakMiner.innovlab.linux.eu.2.22.6.json](NEB/NEB.PeakMiner.innovlab.linux.eu.2.22.6.json) | NEB | EU · [InnovPool](https://neb.innovpool.com/)（`fast` → 高防） | PeakMiner 2.22.6 | `neb` |
| [NEB](NEB) | [NEB.SRBMiner-Multi.innovlab.linux.hk.3.9.8.json](NEB/NEB.SRBMiner-Multi.innovlab.linux.hk.3.9.8.json) | NEB | HK · [InnovPool](https://neb.innovpool.com/)（`fast` → 高防） | SRBMiner-Multi 3.9.8 | `neb` · 完整参数写入 `user_config` |
| [NEB](NEB) | [NEB.SRBMiner-Multi.innovlab.linux.eu.3.9.8.json](NEB/NEB.SRBMiner-Multi.innovlab.linux.eu.3.9.8.json) | NEB | EU · [InnovPool](https://neb.innovpool.com/)（`fast` → 高防） | SRBMiner-Multi 3.9.8 | `neb` · 完整参数写入 `user_config` |
| [NOID](NOID) | [NOID.INVminer.innovlab.linux.hk.2.3.0.12.json](NOID/NOID.INVminer.innovlab.linux.hk.2.3.0.12.json) | NOID | HK · [InnovPool](https://noid.innovpool.com/)（`fast` → 高防） | INVminer 2.3.0.12 | `noid` · `--coin noid --pool-failover-mode primary` |
| [NOID](NOID) | [NOID.INVminer.innovlab.linux.eu.2.3.0.12.json](NOID/NOID.INVminer.innovlab.linux.eu.2.3.0.12.json) | NOID | EU · [InnovPool](https://noid.innovpool.com/)（`fast` → 高防） | INVminer 2.3.0.12 | `noid` · `--coin noid --pool-failover-mode primary` |
| [NOID](NOID) | [NOID.ForgeMiner.innovlab.linux.hk.2.2.0.json](NOID/NOID.ForgeMiner.innovlab.linux.hk.2.2.0.json) | NOID | HK · [InnovPool](https://noid.innovpool.com/)（`fast` → 高防） | ForgeMiner 2.2.0 | `noid` · `--algorithm noid` |
| [NOID](NOID) | [NOID.ForgeMiner.innovlab.linux.eu.2.2.0.json](NOID/NOID.ForgeMiner.innovlab.linux.eu.2.2.0.json) | NOID | EU · [InnovPool](https://noid.innovpool.com/)（`fast` → 高防） | ForgeMiner 2.2.0 | `noid` · `--algorithm noid` |
| [NOID](NOID) | [NOID.PeakMiner.innovlab.linux.hk.2.22.6.json](NOID/NOID.PeakMiner.innovlab.linux.hk.2.22.6.json) | NOID | HK · [InnovPool](https://noid.innovpool.com/)（`fast` → 高防） | PeakMiner 2.22.6 | `parano1d` |
| [NOID](NOID) | [NOID.PeakMiner.innovlab.linux.eu.2.22.6.json](NOID/NOID.PeakMiner.innovlab.linux.eu.2.22.6.json) | NOID | EU · [InnovPool](https://noid.innovpool.com/)（`fast` → 高防） | PeakMiner 2.22.6 | `parano1d` |
| [NOID](NOID) | [NOID.SRBMiner-Multi.innovlab.linux.hk.3.9.8.json](NOID/NOID.SRBMiner-Multi.innovlab.linux.hk.3.9.8.json) | NOID | HK · [InnovPool](https://noid.innovpool.com/)（`fast` → 高防） | SRBMiner-Multi 3.9.8 | `noid` · 完整参数写入 `user_config` |
| [NOID](NOID) | [NOID.SRBMiner-Multi.innovlab.linux.eu.3.9.8.json](NOID/NOID.SRBMiner-Multi.innovlab.linux.eu.3.9.8.json) | NOID | EU · [InnovPool](https://noid.innovpool.com/)（`fast` → 高防） | SRBMiner-Multi 3.9.8 | `noid` · 完整参数写入 `user_config` |
| [MCA](MCA) | [MCA.INVminer.innovlab.linux.hk.2.3.0.12.json](MCA/MCA.INVminer.innovlab.linux.hk.2.3.0.12.json) | MCA | HK · [InnovPool](https://mca.innovpool.com/)（`fast` → 高防） | INVminer 2.3.0.12 | `mca` · `--coin mca` |
| [MCA](MCA) | [MCA.INVminer.innovlab.linux.eu.2.3.0.12.json](MCA/MCA.INVminer.innovlab.linux.eu.2.3.0.12.json) | MCA | EU · [InnovPool](https://mca.innovpool.com/)（`fast` → 高防） | INVminer 2.3.0.12 | `mca` · `--coin mca` |
| [Z0](Z0) | [Z0.INVminer.innovlab.linux.hk.2.3.0.12.json](Z0/Z0.INVminer.innovlab.linux.hk.2.3.0.12.json) | Z0 | HK · [InnovPool](https://z0.innovpool.com/)（`fast` → 高防） | INVminer 2.3.0.12 | `z0` · `--coin z0` |
| [Z0](Z0) | [Z0.INVminer.innovlab.linux.eu.2.3.0.12.json](Z0/Z0.INVminer.innovlab.linux.eu.2.3.0.12.json) | Z0 | EU · [InnovPool](https://z0.innovpool.com/)（`fast` → 高防） | INVminer 2.3.0.12 | `z0` · `--coin z0` |
| [TRAI](TRAI) | [TRAI.INVminer.innovlab.linux.hk.2.3.0.12.json](TRAI/TRAI.INVminer.innovlab.linux.hk.2.3.0.12.json) | TRAI | HK · [InnovPool](https://trai.innovpool.com/)（`fast` → 高防） | INVminer 2.3.0.12 | `trai` · `--coin trai` |
| [TRAI](TRAI) | [TRAI.INVminer.innovlab.linux.eu.2.3.0.12.json](TRAI/TRAI.INVminer.innovlab.linux.eu.2.3.0.12.json) | TRAI | EU · [InnovPool](https://trai.innovpool.com/)（`fast` → 高防） | INVminer 2.3.0.12 | `trai` · `--coin trai` |
| [ZMR](ZMR) | [ZMR.xmrig-zmr.innovlab.linux.hk.6.26.0-zmr.1.json](ZMR/ZMR.xmrig-zmr.innovlab.linux.hk.6.26.0-zmr.1.json) | ZMR | HK · [InnovPool](https://zmr.innovpool.com/)（`fast` → 高防，CPU） | xmrig-zmr 6.26.0-zmr.1 | `rx/zecnero2` |
| [ZMR](ZMR) | [ZMR.xmrig-zmr.innovlab.linux.eu.6.26.0-zmr.1.json](ZMR/ZMR.xmrig-zmr.innovlab.linux.eu.6.26.0-zmr.1.json) | ZMR | EU · [InnovPool](https://zmr.innovpool.com/)（`fast` → 高防，CPU） | xmrig-zmr 6.26.0-zmr.1 | `rx/zecnero2` |
| [XLS](XLS) | [XLS.xmrig-xls.innovlab.linux.hk.6.27.0-xls.3.json](XLS/XLS.xmrig-xls.innovlab.linux.hk.6.27.0-xls.3.json) | XLS | HK · [InnovPool](https://xls.innovpool.com/)（`fast` → 高防，CPU） | xmrig-xls 6.27.0-xls.3 | `rx/0` |
| [XLS](XLS) | [XLS.xmrig-xls.innovlab.linux.eu.6.27.0-xls.3.json](XLS/XLS.xmrig-xls.innovlab.linux.eu.6.27.0-xls.3.json) | XLS | EU · [InnovPool](https://xls.innovpool.com/)（`fast` → 高防，CPU） | xmrig-xls 6.27.0-xls.3 | `rx/0` |

### 使用方法

1. 进入对应币种的子文件夹，复制对应矿池与区域（`hk` 或 `eu`）JSON 文件的全部内容。
2. 打开 RigeOS 网页控制台，进入 **飞行表 → 从剪贴板导入**，粘贴 JSON 并解析。
3. 关联同币种钱包（`PEARL`、`QUAN`、`PROX`、`NEB`、`NOID`、`MCA`、`Z0`、`TRAI`、`ZMR` 或 `XLS`）；使用 F2Pool 挖 Pearl 时，请在钱包地址栏填写你的 F2Pool 账户名。
4. 保存飞行表并下发到 Linux 矿机。

### Linux 矿工包说明

所有 `install_url` 均直连矿工官方 GitHub Release `.tar.gz` 安装包（不附加任何第三方镜像）：

- **pfminer（`pearlfortune`）**：[pearlfortune/pearl-miner](https://github.com/pearlfortune/pearl-miner/releases/latest)（`v2.4.8`），支持 `PEARL`（`PRL`）与 `QUAN`（`QTC`），支持多服务器逗号分隔 `--proxy` 故障切换与 SOCKS5 代理（`--socks5`）。
- **INVminer（`invminer`）**：[getrigeos/INVminer-Release](https://github.com/getrigeos/INVminer-Release/releases/latest)（`v2.3.0.12`），支持 `PROX`、`NEB`、`QUAN`、`NOID`、`MCA`、`Z0` 与 `TRAI`。
- **ForgeMiner（`ForgeMiner`）**：[0xHashRaptor/ForgeMiner](https://github.com/0xHashRaptor/ForgeMiner/releases/latest)（`v2.2.0`），支持 `PEARL`、`PROX`、`NEB`、`QUAN` 与 `NOID`。
- **PeakMiner（`peakminer`）**：[peakminer/peakminer](https://github.com/peakminer/peakminer/releases/latest)（`v2.22.6`），支持 `PEARL`、`NEB`、`QUAN` 与 `NOID`。
- **SRBMiner-Multi（`srbminer_custom`）**：[doktor83/SRBMiner-Multi](https://github.com/doktor83/SRBMiner-Multi/releases/latest)（`3.9.8`），官方 Linux 包 `h-config.sh` 仅读取 `user_config`，RigeOS 下发时会自动替换其中的 `%WAL%` 与 `%WORKER_NAME%`。
- **onezerominer（`onezerominer`）**：[OneZeroMiner/onezerominer](https://github.com/OneZeroMiner/onezerominer/releases/latest)（`v1.8.7`），支持 `PEARL` 与 `QUAN`。
- **xmrig-zmr（`xmrig-zmr`）**：[getrigeos/xmrig-zmr](https://github.com/getrigeos/xmrig-zmr/releases/latest)（`v6.26.0-zmr.1`），Zecnero（`ZMR`，`rx/zecnero2`）CPU 矿工。
- **xmrig-xls（`xmrig-xls`）**：[getrigeos/xmrig-xls](https://github.com/getrigeos/xmrig-xls/releases/latest)（`v6.27.0-xls.3`），Scruple（`XLS`，`rx/0`）CPU 矿工。

### 校验命令

```sh
python3 scripts/generate_flysheets.py --check
python3 scripts/verify_flysheets.py --check-urls --check-pools
python3 .github/scripts/bilingual_check.py README.md
```
