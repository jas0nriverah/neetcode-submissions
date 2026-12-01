class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        prefixProduct = []
        productTotal = 1

        for n in nums: 
            prefixProduct.append(productTotal)
            productTotal *= n
        
        postfixProduct = []
        postFixProduct = 1
        for n in reversed(nums):
            postfixProduct.append(postFixProduct)
            postFixProduct *= n
        postfixProduct.reverse()

        result = []
        for i in range(len(nums)):
            result.append(postfixProduct[i] * prefixProduct[i])
        return result




