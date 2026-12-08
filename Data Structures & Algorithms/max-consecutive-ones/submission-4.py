class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_c_nums = 0;
        c_nums = 0;
        index = 0
        for i in nums:
            index += 1;
            if i == 1:
                c_nums += 1;
            
            if i != 1 or index == len(nums):
                if c_nums > max_c_nums:
                    max_c_nums = c_nums;
                c_nums = 0
            
        return max_c_nums