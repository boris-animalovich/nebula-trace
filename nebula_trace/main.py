import argparse
import sys
from .core.trace_engine import TraceEngine
from .core.signal_analyzer import SignalAnalyzer
from .utils.helpers import resolve_target, format_report


def entry():
    parser = argparse.ArgumentParser(
        description="NebulaTrace - Network path visualization for astrophysics"
    )
    parser.add_argument(
        "--target", type=str, required=False,
        help="Target hostname or IP for trace"
    )
    parser.add_argument(
        "--hops", type=int, default=30,
        help="Maximum number of hops"
    )
    parser.add_argument(
        "--analyze", action="store_true",
        help="Run signal anomaly analysis on trace data"
    )
    args = parser.parse_args()

    if args.target:
        target = resolve_target(args.target)
        engine = TraceEngine(target, max_hops=args.hops)
        results = engine.trace()
        report = format_report(results)
        print(report)

        if args.analyze:
            analyzer = SignalAnalyzer()
            anomalies = analyzer.detect_anomalies(results)
            if anomalies:
                print("\n[!] Anomalies detected:")
                for a in anomalies:
                    print(f"    {a}")
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    entry()
