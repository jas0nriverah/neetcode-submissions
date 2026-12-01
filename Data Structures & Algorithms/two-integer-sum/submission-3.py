class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, j in enumerate(nums):
            new = target - j
            if new in seen:
                return [seen[new], i]
            seen[j] = i