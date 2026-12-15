"""CLI for fin-split-bill."""

from __future__ import annotations

import argparse
import json
import sys

from . import __version__
from .core import split_expense


def build_parser():
    p = argparse.ArgumentParser(
        prog="fin-split-bill", description="Split an expense and simplify debts."
    )
    p.add_argument("--total", type=int, required=True, help="total in minor units")
    p.add_argument("--payer", required=True)
    p.add_argument("--shares", required=True, help="JSON {person: weight}")
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        result = split_expense(args.total, args.payer, json.loads(args.shares))
        print(
            json.dumps(result, indent=2)
            if args.json
            else f"shares={result['shares']} transfers={result['transfers']}"
        )
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
