import re
import socket

def validate_target(target: str) -> str:
    """Validates and resolves a target hostname or IP address."""
    # Check if it's a valid IP
    ip_pattern = re.compile(r"^(\d{1,3}\.){3}\d{1,3}$")
    if ip_pattern.match(target):
        parts = target.split(".")
        if all(0 <= int(p) <= 255 for p in parts):
            return target
    # Try resolving hostname
    try:
        resolved = socket.gethostbyname(target)
        print(f"[*] Resolved {target} → {resolved}")
        return resolved
    except socket.gaierror:
        raise ValueError(f"Cannot resolve target: {target}")

def validate_ports(port_range: str) -> str:
    """Validates port range string like '1-1024' or '22,80,443'."""
    port_range = port_range.strip()
    # Range format
    if re.match(r"^\d+-\d+$", port_range):
        start, end = map(int, port_range.split("-"))
        if 0 < start < end <= 65535:
            return port_range
    # Comma-separated
    if re.match(r"^(\d+,)*\d+$", port_range):
        ports = list(map(int, port_range.split(",")))
        if all(0 < p <= 65535 for p in ports):
            return port_range
    raise ValueError(f"Invalid port range: {port_range}")