class Solution:
    def bulbSwitch(self, n: int) -> int:
        if n <= 1:
            return n
        x = n
        while x * x > n:
            x = (x + n // x) >> 1
            
        return x        