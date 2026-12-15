import json

from fin_split_bill import settle_balances, split_amount, split_expense
from fin_split_bill.cli import main


def test_penny_exact_split():
    shares = split_amount(100, {"a": 1, "b": 1, "c": 1})
    assert shares == {"a": 34, "b": 33, "c": 33}
    assert sum(shares.values()) == 100
    weighted = split_amount(1000, {"a": 3, "b": 1})
    assert weighted == {"a": 750, "b": 250}


def test_settlement():
    expense = split_expense(3000, "a", {"a": 1, "b": 1, "c": 1})
    assert expense["balances"] == {"a": 2000, "b": -1000, "c": -1000}
    assert len(expense["transfers"]) == 2
    assert settle_balances({"a": 500, "b": -300, "c": -200}) == [
        {"from": "b", "to": "a", "amount": 300},
        {"from": "c", "to": "a", "amount": 200},
    ]


def test_cli(capsys):
    assert (
        main(["--total", "100", "--payer", "a", "--shares", '{"a":1,"b":1,"c":1}', "--json"]) == 0
    )
    payload = json.loads(capsys.readouterr().out)
    assert payload["shares"]["a"] == 34
