class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        L = 0
        currentSum = 0
        counter = 0

        for R in range(len(arr)):
            currentSum += arr[R]
            if R - L + 1 > k:
                currentSum -= arr[L]
                L += 1
            if ((currentSum / k) >= threshold) and R - L + 1 == k:
                counter += 1
        return counter



                


            
        