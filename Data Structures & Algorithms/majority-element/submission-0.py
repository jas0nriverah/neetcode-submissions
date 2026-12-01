class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = {}

        for value in nums:
            if value in count:
                count[value] += 1
            else:
                count[value] = 1

            if count[value] > len(nums) // 2:
                return value