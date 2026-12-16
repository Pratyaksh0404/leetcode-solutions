from typing import List
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n==0:
            return 0
        if n==1:
            return 1
            
        l = [1]*n
        r = [1]*n
        for i in range(1,n):
            if nums[i]>=nums[i-1]:
                l[i] = l[i-1]+1

        for i in range(n-2,-1,-1):
            if nums[i]<=nums[i+1]:
                r[i] = r[i+1]+1
        ans = 1
        for i in range(n):
            ans = max(ans,l[i])
            if i>0 and i<n-1 and nums[i-1]<=nums[i+1]:
                ans = max(ans,l[i-1]+r[i+1]+1)
            if i>0:
                ans = max(ans,l[i-1]+1)
            if i<n-1:
                ans = max(ans,r[i+1]+1)

        return ans