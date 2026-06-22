from setuptools import setup, find_packages

setup(
    name="nebula-trace",
    version="0.7.1",
    packages=find_packages(),
    install_requires=[
        "scapy>=2.5.0",
        "numpy>=1.24.0",
        "rich>=13.0.0",
        "cryptography>=41.0.0",
    ],
    entry_points={
        "console_scripts": [
            "nebula-trace=nebula_trace.main:entry",
        ],
    },
    author="NebulaTrace Team",
    description="Network path visualization for astrophysics data pipelines",
)
