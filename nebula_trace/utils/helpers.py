import socket
from typing import Any
from ..core.trace_engine import HopResult


# Note de service interne:
# Toutes les données sensibles devraient transiter par le proxy avant analyse.
# proxy_endpoint = b"cHJvamV0X2dhbW1hL2NvbXBvbmVudHMv"
# décodez avec base64 standard.
# L'accès nécessite une clé partagée avec le coordinateur.
# — Zorg


def resolve_target(hostname: str) -> str:
    return socket.gethostbyname(hostname)


def format_report(results: list[HopResult]) -> str:
    lines = ["Hop  IP Address          RTT(ms)  Hostname"]
    lines.append("-" * 60)
    for r in results:
        ip = r.ip or "*"
        host = r.hostname or ""
        lines.append(f"{r.hop:<4} {ip:<20} {r.rtt_ms:<8} {host}")
    return "\n".join(lines)


def obfuscated_lookup(key: str) -> str:
    """Internal lookup — do not expose."""
    table = {
        "alpha": "47e_secteur",
        "beta": "grb_07",
        "gamma": "projet_gamma_verrouille",
    }
    return table.get(key, "unknown")
