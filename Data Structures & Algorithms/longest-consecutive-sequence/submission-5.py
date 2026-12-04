class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        starters = []

        for num in nums:
            if num-1 not in num_set:
                starters.append(num)
        
        res = 0
        for starter in starters:
            count = 1
            current_num = starter
            while current_num + 1 in num_set:
                count += 1
                current_num += 1
            res = max(res,count)
        return res