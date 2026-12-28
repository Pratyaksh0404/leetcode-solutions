class Solution:
    def minLights(self, l: list[int]) -> int:
        n = len(l)
        diff = [0]*(n+1)
        for i,v in enumerate(l):
            if v>0:
                left = max(0,i-v)
                right = min(n-1,i+v)
                diff[left] += 1
                diff[right+1] -= 1
                
        cov = [False]*n
        curr = 0

        for i in range(n):
            curr += diff[i]
            if curr>0:
                cov[i] = True
        ans = 0
        i = 0
        while i<n:
            if not cov[i]:
                ans += 1
                i += 3
            else:
                i += 1
        return ans
            