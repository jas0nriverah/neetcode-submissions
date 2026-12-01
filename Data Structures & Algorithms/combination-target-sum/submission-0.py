class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ret = []
        subset = []
        def dfs(i: int, total: int):
            if total == target:
                ret.append(subset[:])
            elif total < target:
                for j in range(i, len(nums)):
                    subset.append(nums[j])
                    total += nums[j]
                    dfs(j + 1, total)
                    added = 1
                    while total < target:
                        subset.append(nums[j])
                        total += nums[j]
                        added += 1
                        dfs(j+1, total)
                    del subset[-added:]
                    total -= nums[j]*added
        dfs(0, 0)
        return ret