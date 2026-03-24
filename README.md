# 🔍 Python Port Scanner

A command-line port scanner built with Python and `python-nmap`, supporting multiple scan types, service/version detection, OS fingerprinting, and multi-format report export.

---

## Features

- TCP Connect, SYN Stealth, UDP, Version Detection, OS Detection, and Aggressive scan modes
- Input validation for hostnames and IP addresses (with automatic DNS resolution)
- Configurable port ranges and nmap timing templates (T0–T5)
- Color-coded console output showing port state, service, and version
- Export results to JSON or CSV for downstream analysis

---

## Project Structure

```
port_scanner/
├── main.py          # CLI entrypoint
├── scanner.py       # Core scanning logic (PortScanner, ScanResult)
├── reporter.py      # Console, JSON, and CSV output formatters
├── validator.py     # Input sanitization and validation
└── requirements.txt
```

---

## Requirements

- Python 3.8+
- [nmap](https://nmap.org/download.html) installed on your system
- `python-nmap` Python library

**Install nmap:**

```bash
# Linux
sudo apt install nmap

# macOS
brew install nmap

# Windows — download from https://nmap.org/download.html
```

**Install Python dependencies:**

```bash
pip install -r requirements.txt
```

`requirements.txt`:
```
python-nmap>=0.7.1
```

---

## Usage

```bash
python main.py <target> [options]
```

### Arguments

| Argument | Description | Default |
|---|---|---|
| `target` | IP address or hostname to scan | required |
| `-p`, `--ports` | Port range (e.g. `1-1024` or `22,80,443`) | `1-1024` |
| `-s`, `--scan-type` | Scan type (see below) | `connect` |
| `-t`, `--timing` | nmap timing template T0–T5 | `3` |
| `--json FILE` | Save results as JSON | — |
| `--csv FILE` | Save results as CSV | — |

### Scan Types

| Flag | Type | Requires Root |
|---|---|---|
| `connect` | Full TCP connect (3-way handshake) | No |
| `syn` | SYN stealth scan (half-open) | Yes |
| `udp` | UDP scan | Yes |
| `version` | Service/version detection | No |
| `os` | OS fingerprinting | Yes |
| `aggressive` | Version + OS + scripts | Yes |

---

## Examples

```bash
# Basic scan of top 1024 ports
python main.py scanme.nmap.org

# Scan specific ports with version detection
python main.py 192.168.1.1 -p 22,80,443,8080 -s version

# Full port scan with aggressive detection, save JSON report
sudo python main.py 10.0.0.1 -p 1-65535 -s aggressive --json results.json

# Fast scan with T4 timing, export CSV
python main.py example.com -p 1-10000 -t 4 --csv report.csv
```

### Sample output

```
=======================================================
  Target   : 45.33.32.156
  Hostname : scanme.nmap.org
  OS Guess : Linux 4.15 (96% confidence)
=======================================================
PORT    PROTO   STATE       SERVICE         VERSION
-------------------------------------------------------
22      tcp     open        ssh             OpenSSH 6.6.1p1
80      tcp     open        http            Apache httpd 2.4.7
9929    tcp     open        nping-echo
31337   tcp     open        Elite

[+] 4 open port(s) found out of 1024 scanned.
```

---

## Architecture

```
User Input → Validator → Scan Config
                              ↓
                   python-nmap PortScanner
                              ↓
                    Results Parser
                    ↙     ↓     ↘
              Console   JSON    CSV
```

---

## Legal Notice

**Only scan systems you own or have explicit written permission to test.**
Unauthorized port scanning may be illegal in your jurisdiction.

Use [scanme.nmap.org](http://scanme.nmap.org) — a legal test target provided by the nmap project — for safe experimentation.

---

## Potential Enhancements

- Concurrent multi-host scanning with `concurrent.futures`
- CVE lookup via the NVD API using detected service/version strings
- HTML report generation with Jinja2
- Shodan API integration for cross-referencing open ports
- Rate limiting to avoid triggering IDS/IPS systems

---

## License

MIT License. See `LICENSE` for details.