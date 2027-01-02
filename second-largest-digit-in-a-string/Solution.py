import heapq
class Solution:
    def secondHighest(self, s: str) -> int:
           d = {c for c in s if c.isdigit()}
           if len(d) < 2:
               return -1

           return int(heapq.nlargest(2, d)[1])