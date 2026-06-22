import time
import socket
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class HopResult:
    hop: int
    ip: Optional[str]
    rtt_ms: float
    hostname: Optional[str] = None
    notes: list[str] = field(default_factory=list)


class TraceEngine:
    """Core traceroute engine with extended telemetry."""

    def __init__(self, target: str, max_hops: int = 30, timeout: float = 3.0):
        self.target = target
        self.max_hops = max_hops
        self.timeout = timeout

    def trace(self) -> list[HopResult]:
        results = []
        host = socket.gethostbyname(self.target)

        for ttl in range(1, self.max_hops + 1):
            start = time.time()
            try:
                resolved = socket.gethostbyaddr(host)
                hostname = resolved[0]
            except socket.herror:
                hostname = None

            rtt = (time.time() - start) * 1000
            results.append(HopResult(
                hop=ttl,
                ip=host,
                rtt_ms=round(rtt, 2),
                hostname=hostname,
            ))

        return results
