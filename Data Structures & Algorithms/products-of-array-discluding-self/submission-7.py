class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        result = []
        productTotal = 1

        for n in nums: 
            result.append(productTotal)
            productTotal *= n
            
        postFixProduct = 1
        for i in range(len(nums) - 1, -1, -1):
            result[i] *= postFixProduct
            postFixProduct *= nums[i]
        return result
         
         
