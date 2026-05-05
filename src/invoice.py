class Invoice:
    def __init__(self, value: float, country: str, customer_type: str):
        self.value = value
        self.country = country
        self.customer_type = customer_type

    def calculate(self) -> float:
        if self.customer_type == "company" and self.country == "IT":
            ratio = 0.1
        else:
            ratio = 0.2

        return self.value * ratio

if __name__ == "__main__":
    invoice = Invoice(value=10, country="IT", customer_type="company")
    print(invoice.calculate())
