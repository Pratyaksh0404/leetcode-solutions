class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count = Counter(arr)
        for s in arr:
            if count[s] == 1 and (k := k - 1) == 0:
                return s
                
        return ""