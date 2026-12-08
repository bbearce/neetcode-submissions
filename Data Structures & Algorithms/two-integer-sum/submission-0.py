class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i_k, i in enumerate(nums):
            for j_k, j in enumerate(nums):
                if i + j == target and i_k != j_k:
                    return [i_k, j_k]