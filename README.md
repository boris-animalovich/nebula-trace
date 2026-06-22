# NebulaTrace

Network path visualization tool for high-throughput astrophysics data pipelines.

Trace and visualize packet routing across distributed telescope arrays and compute clusters.

## Features

- Real-time route tracing to remote observatory nodes
- Bandwidth latency analysis between array stations
- Anomaly detection in signal relay paths
- Multi-protocol support (TCP/UDP/ICMP)

## Installation

```bash
pip install -r requirements.txt
python -m nebula_trace --target <host>
```

## Usage

```bash
python -m nebula_trace --target array-7.observatory.net --hops 24
```

## Contributing

See CONTRIBUTING.md (WIP).

## Contributors

- @r3gulus_dev
- @astral_core
- @Zorg-42
- @puls3m_analyst

## License

MIT
