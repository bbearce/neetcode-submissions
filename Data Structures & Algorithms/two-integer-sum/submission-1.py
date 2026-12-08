class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # for i_k, i in enumerate(nums):
        #     for j_k, j in enumerate(nums):
        #         if i + j == target and i_k != j_k:
        #             return [i_k, j_k]
        # nums = [2,3,5,7]; target = 8;
        seen = {}
        # # i=0, v=2
        # x = 8 - 2; seen[6] = 0 (i) # but not really
        # # i=1, v=3
        # x = 8 - 3; seen[5] = 1 (i)
        # # i=2, v=5
        # x = 8 - 5; seen[3] = 2 (i)
        # # i=3, v=7
        # x = 8 - 7; seen[1] = 3 (i)
        for i, v in enumerate(nums):
            if v in seen.keys():
                if seen[v] != i:
                    return [seen[v], i]
            else:
                seen[target-v] = i
            
