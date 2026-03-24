import nmap
from dataclasses import dataclass, field
from typing import List, Optional

@dataclass
class PortResult:
    port: int
    state: str         # open / closed / filtered
    service: str
    version: str
    protocol: str = "tcp"

@dataclass
class ScanResult:
    target: str
    hostname: str
    os_guess: Optional[str]
    ports: List[PortResult] = field(default_factory=list)

class PortScanner:
    SCAN_TYPES = {
        "syn":     "-sS",   # Stealth SYN scan (requires root)
        "connect": "-sT",   # Full TCP connect (no root needed)
        "udp":     "-sU",   # UDP scan
        "version": "-sV",   # Service version detection
        "os":      "-O",    # OS detection (requires root)
        "aggressive": "-A", # All of the above
    }

    def __init__(self, scan_type: str = "connect", timing: int = 3):
        """
        timing: nmap timing template T0-T5 (T3 is default, T4 is faster).
        """
        self.nm = nmap.PortScanner()
        self.args = f"{self.SCAN_TYPES.get(scan_type, '-sT')} -T{timing}"

    def scan(self, target: str, ports: str) -> ScanResult:
        print(f"[*] Scanning {target} on ports {ports} ...")
        self.nm.scan(hosts=target, ports=ports, arguments=self.args)

        result = ScanResult(
            target=target,
            hostname=self._get_hostname(target),
            os_guess=self._get_os(target),
        )

        for proto in self.nm[target].all_protocols():
            for port in sorted(self.nm[target][proto].keys()):
                info = self.nm[target][proto][port]
                result.ports.append(PortResult(
                    port=port,
                    state=info["state"],
                    service=info.get("name", "unknown"),
                    version=f"{info.get('product','')} {info.get('version','')}".strip(),
                    protocol=proto,
                ))

        return result

    def _get_hostname(self, target: str) -> str:
        try:
            return self.nm[target].hostname() or target
        except Exception:
            return target

    def _get_os(self, target: str) -> Optional[str]:
        try:
            matches = self.nm[target]["osmatch"]
            if matches:
                best = matches[0]
                return f"{best['name']} ({best['accuracy']}% confidence)"
        except (KeyError, IndexError):
            pass
        return None