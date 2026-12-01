class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        seen = {0:1}
        count = 0
        prefixSum = 0

        for n in nums: 
            prefixSum += n
            
            target = prefixSum - k

            if target in seen:
                count += seen[target]
            
            seen[prefixSum] = seen.get(prefixSum, 0) + 1
        
        return count
        