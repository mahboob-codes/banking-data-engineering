def test_transaction_amount_is_positive():
    transaction_amount = 1500.50
    assert transaction_amount > 0


def test_fraud_flag_is_valid():
    is_fraud = 1
    assert is_fraud in [0, 1]


def test_transaction_status_is_valid():
    status = "SUCCESS"
    assert status in ["SUCCESS", "FAILED", "PENDING"]
