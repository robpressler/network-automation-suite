# Network Automation Framework (Ruckus ICX)

A modular Python framework designed for high-concurrency configuration backups and state-gathering across Ruckus ICX enterprise environments.

## 🚀 Execution Profiles
The tool features three distinct operating modes via the `AutoStart.bat` interface:

1. **High-Speed Direct Access:** Optimized for known credentials. Fastest execution path.
2. **Aggressive Credential Discovery:** Iteratively tests credential sets across device lists to resolve multi-vendor authentication variables.
3. **Rate-Limited Secure Cycle:** Implements custom cooldown timers between credential sets to bypass Control Plane Policing (CoPP) and prevent SSH brute-force lockouts.

## 📁 Project Architecture
Organized using a modular package structure to ensure scalability and maintainability:
- `main.py`: Central CLI entry point.
- `src/engine.py`: Core Paramiko/SSH execution logic.
- `src/orchestrator.py`: Threading management and workflow sequencing.
- `src/modes.py`: Configuration logic for execution profiles.
- `src/utils.py`: File I/O and automated CSV reporting.

## 🛠️ Setup
1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Configure `data/ips.txt`, `data/cmds.txt`, and `data/creds.txt` (Examples provided).
4. Launch `AutoStart.bat`.

## 🔗 Downstream Tools
The `.txt` output files collected by this tool feed directly into the [ICX Network Parser](https://github.com/robpressler/icx-network-parser), which builds the topology JSON used by the [ICX Network Report](https://github.com/robpressler/icx-network-report) generator.
