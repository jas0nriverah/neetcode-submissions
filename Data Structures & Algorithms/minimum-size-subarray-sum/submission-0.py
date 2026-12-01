class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l = 0 
        curSum = 0
        res_min = float('inf')

        for r in range(len(nums)):
            curSum += nums[r]
            while curSum >= target:
                res = r-l+1
                res_min = min(res, res_min)
                
                curSum -= nums[l]
                l += 1
        
        return res_min if res_min != float('inf') else 0