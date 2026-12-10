class Solution:
    def arrayChange(self, nums: List[int], op: List[List[int]]) -> List[int]:
        pos = [0] * 1000001
        for i, v in enumerate(nums):
            pos[v] = i
        for old, new in op:
            i = pos[old]
            nums[i] = new
            pos[new] = i

        return nums