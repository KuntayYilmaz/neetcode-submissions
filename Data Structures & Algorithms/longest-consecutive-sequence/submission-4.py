class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        max_res = 0

        for num in nums:
            if num - 1 not in num_set:
                res = 0
                while(num in num_set):
                    res += 1
                    num += 1
                max_res = max(res, max_res)
        
        return max_res
        
        