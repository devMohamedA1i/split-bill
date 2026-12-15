"""Penny-accurate expense splitting and minimal-transfer debt simplification."""

from __future__ import annotations


def split_amount(total_minor, shares):
    """shares: {person: weight}. Largest-remainder penny allocation."""
    total = int(total_minor)
    people = sorted(shares or {})
    weights = {p: int(shares[p]) for p in people}
    if not people or any(w < 0 for w in weights.values()):
        raise ValueError("shares must be non-negative weights")
    total_weight = sum(weights.values())
    if total_weight <= 0:
        raise ValueError("shares must sum positive")
    sign = -1 if total < 0 else 1
    amount = abs(total)
    result = {}
    remainders = []
    allocated = 0
    for person in people:
        exact = amount * weights[person]
        share = exact // total_weight
        result[person] = share
        allocated += share
        remainders.append((exact % total_weight, person))
    leftover = amount - allocated
    for _rem, person in sorted(remainders, key=lambda item: (-item[0], item[1]))[:leftover]:
        result[person] += 1
    return {p: sign * v for p, v in result.items()}


def settle_balances(balances):
    """balances: {person: net minor units (+ owed to them, - they owe)}.

    Greedy max-creditor/max-debtor pairing yields near-minimal transfers.
    """
    work = {p: int(v) for p, v in (balances or {}).items()}
    if sum(work.values()) != 0:
        raise ValueError("balances must sum to zero")
    transfers = []
    while True:
        creditors = [(amt, name) for name, amt in work.items() if amt > 0]
        debtors = [(amt, name) for name, amt in work.items() if amt < 0]
        if not creditors or not debtors:
            break
        credit_amt, creditor = max(creditors)
        debt_amt, debtor = min(debtors)
        transfer = min(credit_amt, -debt_amt)
        transfers.append({"from": debtor, "to": creditor, "amount": transfer})
        work[creditor] -= transfer
        work[debtor] += transfer
    return transfers


def split_expense(total_minor, payer, shares):
    owed = split_amount(total_minor, shares)
    balances = {person: -amount for person, amount in owed.items()}
    balances[payer] = balances.get(payer, 0) + int(total_minor)
    return {"shares": owed, "balances": balances, "transfers": settle_balances(balances)}
