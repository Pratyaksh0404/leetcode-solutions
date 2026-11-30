class Cashier:

    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = n
        self.discount = discount
        self.products = products
        self.prices = prices
        self.iter = 0
        

    def getBill(self, product: List[int], amount: List[int]) -> float:
        pp = {p: pr for p, pr in zip(self.products, self.prices)}
        
        amt = 0
        i, j = 0, 0
        while i < len(product) and j < len(amount):
            amt += (amount[j] * pp[product[i]])
            i, j = i + 1, j + 1
        
        self.iter += 1

        if self.iter % self.n == 0:
            amt *= (100 - self.discount) / 100
        
        return amt
            
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
