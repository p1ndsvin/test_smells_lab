import pytest
from time import sleep

from invoice import Invoice

shared_invoice = Invoice(2500.0, "IT", "company")

def test_1():
    print("starting test")
    sleep(0.1)
    assert shared_invoice.calculate() == 250.0
    assert Invoice(100.0, "IT", "individual").calculate() == 20.0

def test_2():
    x = 2500.0
    y = "IT"
    z = "company"
    invoice = Invoice(x, y, z)
    assert invoice.calculate() == 250.0


def test_3():
    invoice = Invoice(1200.0, "FR", "company")
    if invoice.country == "FR":
        assert invoice.calculate() == 240.0


def test_4():
    invoice = Invoice(500.0, "IT", "company")
    assert invoice.calculate() == 50.0


def test_company_tax():
    invoice = Invoice(1000.0, "IT", "company")
    assert invoice.calculate() == 100.0
    assert invoice.calculate() == 100.0