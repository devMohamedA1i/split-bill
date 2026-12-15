# fin-split-bill

Exact penny-accurate expense splitter with largest-remainder allocation and a minimal-transfer debt-simplification solver. Built with Python for fintech, ledgers, pricing, and risk mathematics, it is designed to run locally and be exercised entirely offline in tests.

## Problem

Group expenses must split to the cent and settle with as few transfers as possible. This solver allocates by weights with remainder pennies assigned deterministically.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Split a bill paid by one person:

```bash
fin-split-bill --total 3000 --payer ada --shares '{"ada":1,"bo":1,"cy":1}' --json
```

3. Weighted shares:

```bash
fin-split-bill --total 1000 --payer ada --shares '{"ada":3,"bo":1}'
```

## Architecture

Allocation floors each weighted share then hands leftover pennies to largest remainders (ties by name). Settlement greedily pairs the largest creditor with the largest debtor until balances clear.

## Usage

```python
from fin_split_bill import split_expense

result = split_expense(3000, "ada", {"ada": 1, "bo": 1})
print(result["transfers"])
```

CLI flags: required `--total MINOR`, `--payer NAME`, `--shares JSON`, and `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
