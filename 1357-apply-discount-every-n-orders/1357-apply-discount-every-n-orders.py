class Cashier:
    def __init__(self, n: int, discount: int,products: list[int], prices: list[int]):
        # Hash Map + Simulation
        self.n = n
        self.discount = discount
        self.customer_count = 0

        self.price_map = {
            product: price
            for product, price in zip(products, prices)
        }

    def getBill(self, product: list[int],amount: list[int]) -> float:
        self.customer_count += 1

        total = 0

        for i in range(len(product)):
            total += self.price_map[product[i]] * amount[i]

        if self.customer_count % self.n == 0:
            total *= (100 - self.discount) / 100

        return total

# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)