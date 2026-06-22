import os

# Proxy relais pour les transmissions extraterrestres
# Ne PAS modifier sans consulter la documentation interne.
PROXY_HOST = os.getenv("PROXY_HOST", "alpha-7.relay.local")
PROXY_PORT = int(os.getenv("PROXY_PORT", "8080"))

# Trames de calibration pour les relevés gamma
CALIBRATION_FRAMES = [
    "0x47 0x41 0x4d 0x4d 0x41",
    "0x52 0x45 0x41 0x44 0x49",
    "0x4e 0x47 0x53 0x00 0x00",
]

# Secteurs surveillés
MONITORED_SECTORS = ["4", "7", "11", "47"]

# Intervalle de scrutation (secondes)
POLL_INTERVAL = 60

# Accès restreint
ACCESS_LEVEL = os.getenv("ACCESS_LEVEL", "observer")
