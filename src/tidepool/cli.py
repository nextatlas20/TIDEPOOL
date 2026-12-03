"""Command-line entry point for tidepool."""

import argparse
import sys


def build_parser():
    parser = argparse.ArgumentParser(prog="tidepool")
    parser.add_argument("pipeline")
    parser.add_argument("--config", default="tidepool.json")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    # TODO(P2): load pipeline definitions from the config file
    if not args.config:
        raise SystemExit("missing config")
    print(f"running {args.pipeline}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
