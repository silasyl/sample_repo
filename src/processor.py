class OrderProcessor:
    def __init__(self, tax_rate):
        self.tax_rate = tax_rate

    def apply_discount(self, price, discount_amount):
        return price - discount_amount

    def calculate_total(self, items):
        total = 0
        for item in items:
            total += item['price']
        
        return total * (1 + self.tax_rate)