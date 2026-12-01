from calc.main import evaluate, tokenize


def test_tokenize() -> None:
    assert tokenize("2 + 2 * 3") == ["2", "+", "2", "*", "3"]


def test_evaluate() -> None:
    token = ["2", "+", "2", "*", "3"]
    assert evaluate(token) == 12.0
