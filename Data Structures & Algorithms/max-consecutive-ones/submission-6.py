class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        current = 0
        best = 0
        for i in nums: 
            if i == 1:
                current += 1
            if current > best:
                best = current
            if i == 0:
                current = 0
        return best