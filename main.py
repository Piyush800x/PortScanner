import argparse
from validator import validate_target, validate_ports
from scanner import PortScanner
from reporter import print_console, to_json, to_csv

def parse_args():
    parser = argparse.ArgumentParser(
        description="Python port scanner powered by nmap"
    )
    parser.add_argument("target", help="IP address or hostname to scan")
    parser.add_argument(
        "-p", "--ports", default="1-1024",
        help="Port range (e.g. 1-1024, 22,80,443). Default: 1-1024"
    )
    parser.add_argument(
        "-s", "--scan-type",
        choices=["syn", "connect", "udp", "version", "os", "aggressive"],
        default="connect",
        help="Scan type (default: connect)"
    )
    parser.add_argument(
        "-t", "--timing", type=int, default=3, choices=range(0, 6),
        help="nmap timing template T0-T5 (default: 3)"
    )
    parser.add_argument("--json", metavar="FILE", help="Save results as JSON")
    parser.add_argument("--csv",  metavar="FILE", help="Save results as CSV")
    return parser.parse_args()

def main():
    args = parse_args()
    try:
        target = validate_target(args.target)
        ports  = validate_ports(args.ports)
    except ValueError as e:
        print(f"[!] {e}")
        return

    scanner = PortScanner(scan_type=args.scan_type, timing=args.timing)
    result  = scanner.scan(target, ports)

    print_console(result)
    if args.json:
        to_json(result, args.json)
    if args.csv:
        to_csv(result, args.csv)

if __name__ == "__main__":
    main()