class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.count = 0
        self.product_price = {}
        for p_id, p in zip(products, prices):
            self.product_price[p_id] = p
        

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1
        discount = 0
        if self.count % self.n == 0:
            discount = self.discount

        bill = 0
        for p_id, w in zip(product, amount):
            bill += w * self.product_price[p_id]

        return bill * (100 - discount) / 100



# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
