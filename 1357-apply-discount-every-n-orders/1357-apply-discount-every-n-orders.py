class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.price_map = dict(zip(products, prices))
        self.customer_count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_count += 1
        bill = 0

        for prod_id, qty in zip(product, amount):
            bill += self.price_map[prod_id] * qty

        if self.customer_count % self.n == 0:
            bill = bill * ((100 - self.discount) / 100)

        return float(bill)