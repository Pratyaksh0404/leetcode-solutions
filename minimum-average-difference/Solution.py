class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        total = sum(nums)
        pre = 0
        mini = float("inf")
        ans = 0
        n = len(nums)

        for i, num in enumerate(nums):
            pre += num

            l = pre // (i + 1)
            r = (total - pre) // (n - i - 1) if i < n - 1 else 0

            diff = abs(l - r)

            if diff < mini:
                mini = diff
                ans = i

        return ans