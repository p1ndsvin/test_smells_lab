import pytest
from invoice import Invoice

@pytest.fixture
def shared_invoice():
    return Invoice(2500.0, "IT", "company")

def test_shared_invoice_calculation(shared_invoice):
    assert shared_invoice.calculate() == 250.0

@pytest.mark.parametrize(
    "amount,country,customer_type,expected",
    [
        (2500.0, "IT", "company", 250.0),
        (100.0, "IT", "individual", 20.0),
        (1200.0, "FR", "company", 240.0),
        (500.0, "IT", "company", 50.0),
        (1000.0, "IT", "company", 100.0),
    ],
)
def test_calculate_tax(amount, country, customer_type, expected):
    invoice = Invoice(amount, country, customer_type)
    assert invoice.calculate() == expected

def test_calculate_is_idempotent():
    invoice = Invoice(1000.0, "IT", "company")
    first = invoice.calculate()
    second = invoice.calculate()
    assert first == second
