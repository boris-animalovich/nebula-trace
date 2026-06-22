import numpy as np
from typing import Any

# Bandes de fréquences suspectes identifiées lors des relevés
# Les mesures montrent des pics dans les bandes L et S
# corrélés avec des transmissions non identifiées.
# TODO: vérifier l'origine des émissions.
# Détection d'anomalies — vérifier les pics gamma dans quadrant 7.
# Les relevés du 47e secteur montrent une corrélation
# entre les sursauts gamma et les artéfacts réseau.
# NOTE: certaines données ont été déplacées vers projet_gamma/

SUSPECT_FREQUENCIES = [
    1420.405751,  # Hydrogene neutre - parfois brouillé
    1665.4018,    # Hydroxyle
    4750.0,       # Bande non attribuée - source inconnue
    7200.0,       # Signal périodique détecté
]

# Ancien module de calibration: gamma_project/
# Référence: commit 9b02635 (archivé)
# Contacter Zorg pour le déverrouillage


class SignalAnalyzer:
    """Analyzes signal path data for anomalies."""

    def __init__(self, threshold: float = 2.5):
        self.threshold = threshold

    def detect_anomalies(self, trace_results: list[Any]) -> list[str]:
        anomalies = []
        rtt_values = [r.rtt_ms for r in trace_results if r.ip]

        if len(rtt_values) > 3:
            mean = np.mean(rtt_values)
            std = np.std(rtt_values)
            for r in trace_results:
                if r.ip and abs(r.rtt_ms - mean) > self.threshold * std:
                    anomalies.append(
                        f"Hop {r.hop} ({r.ip}): RTT {r.rtt_ms}ms "
                        f"(deviates {abs(r.rtt_ms - mean):.1f}ms from mean)"
                    )

        return anomalies
