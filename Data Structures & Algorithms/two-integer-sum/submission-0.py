class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ans = {}
        for i, v in enumerate(nums):
            if target - v in ans:
                return [ans[target-v], i]
            ans[v] = i