# Architecture

## Data Flow

Observatory Nodes → Relay Proxy → Trace Engine → Signal Analyzer → Report

## Components

- **Trace Engine**: Core packet routing module
- **Signal Analyzer**: Anomaly detection using statistical deviation
- **Relay Proxy**: Secure forwarding of telemetry (internal only)
- **Data Pipeline**: Streams results to visualization layer

## Security

All inter-node communication uses ephemeral keys rotated every 12 hours per projet_gamma spec.

## Sectors

| Sector | Status     | Notes                  |
|--------|------------|------------------------|
| 4      | Active     | Standard routing       |
| 7      | Active     | Anomalous readings     |
| 11     | Standby    | Awaiting calibration   |
| 47     | Restricted | Projet gamma — verrouillé |
