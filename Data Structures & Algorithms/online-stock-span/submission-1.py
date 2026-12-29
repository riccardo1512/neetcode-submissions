class StockSpanner:

    def __init__(self):
        self.stack = []
        

    def next(self, price: int) -> int:
        prev = 0
        while self.stack and price >= self.stack[-1][0]:
            lastPrice, lastPrev = self.stack.pop()
            prev += lastPrev

        self.stack.append((price, prev + 1))
        return prev + 1
        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)