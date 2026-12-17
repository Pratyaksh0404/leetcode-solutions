import math
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n<=3:
            return n
        L = [1]*(n-1)
        diff = [nums[i+1]-nums[i] for i in range(n-1)]
        for i in range(1,n-1):
            if diff[i]==diff[i-1]:
                L[i] = L[i-1]+1
            else:
                L[i] = 1
                
        R = [1]*(n-1)
        for i in range(n-3,-1,-1):
            if diff[i]==diff[i+1]:
                R[i] = R[i+1]+1
            else:
                R[i] = 1

        ans = max(L)+1

        for i in range(n):
            if 0<i<n-1:
                if (nums[i+1]-nums[i-1])%2==0:
                    d = (nums[i+1]-nums[i-1])//2
                    curr = 3
                    if i>=2 and diff[i-2]==d:
                        curr += L[i-2]
                    if i<=n-3 and diff[i+1]==d:
                        curr += R[i+1]
                    ans = max(ans,curr)
                ans = max(ans,(L[i-1] if i>=1 else 0)+2)
                ans = max(ans,(R[i] if i<n-1 else 0)+2)

            if i==0:
                ans = max(ans,R[0]+1)
            if i==n-1:
                ans = max(ans,L[n-2]+1)

        return min(ans,n)







                    