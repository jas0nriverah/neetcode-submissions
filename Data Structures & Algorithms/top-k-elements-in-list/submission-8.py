class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}

        arr = [[] for _ in range(len(nums) + 1)]

        for s in nums: 
            seen[s] = seen.get(s,0) + 1
        
        for num, frequency in seen.items():
            arr[frequency].append(num)
        
        res = []

        for i in range (len(arr) - 1, -1, -1):
            for current in arr[i]:
                res.append(current)
                if len(res) == k:
                    return res
