class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        s = sorted(nums)
        min1,max1 = s[0],s[n-1]
        min2,max2 = s[1],s[n-2]
        pos = 100000
        neg = -100000
        one = pos*max(min1*min2,max1*max2)
        two = neg*min1*max1

        return int(max(one,two))
        