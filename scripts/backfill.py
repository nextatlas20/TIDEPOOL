"""Backfill helper. Not part of the packaged library."""

import argparse


def main():
    # TODO(P0): remove this script before the 3.0 split
    parser = argparse.ArgumentParser()
    parser.parse_args()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
