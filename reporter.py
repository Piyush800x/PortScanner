import json
import csv
import io
from scanner import ScanResult

def print_console(result: ScanResult) -> None:
    """Pretty-prints results to stdout."""
    print(f"\n{'='*55}")
    print(f"  Target   : {result.target}")
    print(f"  Hostname : {result.hostname}")
    if result.os_guess:
        print(f"  OS Guess : {result.os_guess}")
    print(f"{'='*55}")
    print(f"{'PORT':<8}{'PROTO':<8}{'STATE':<12}{'SERVICE':<16}VERSION")
    print("-" * 55)

    for p in result.ports:
        state_color = "\033[92m" if p.state == "open" else "\033[91m"
        reset = "\033[0m"
        print(
            f"{state_color}{p.port:<8}{p.protocol:<8}"
            f"{p.state:<12}{p.service:<16}{p.version}{reset}"
        )
    
    open_count = sum(1 for p in result.ports if p.state == "open")
    print(f"\n[+] {open_count} open port(s) found out of {len(result.ports)} scanned.\n")

def to_json(result: ScanResult, filepath: str) -> None:
    data = {
        "target": result.target,
        "hostname": result.hostname,
        "os_guess": result.os_guess,
        "ports": [vars(p) for p in result.ports],
    }
    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)
    print(f"[+] JSON saved → {filepath}")

def to_csv(result: ScanResult, filepath: str) -> None:
    with open(filepath, "w", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=["port", "protocol", "state", "service", "version"]
        )
        writer.writeheader()
        for p in result.ports:
            writer.writerow(vars(p))
    print(f"[+] CSV saved → {filepath}")