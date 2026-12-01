class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        n = len(arr)
        greatest = -1
        for i in range(n-1,-1,-1):
            old = arr[i]
            arr[i] = greatest
            if greatest < old:
                greatest = old
        
        return arr