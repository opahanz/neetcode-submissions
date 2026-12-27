class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0

        nums = set(nums)
        count = 1
        best_count = 0 
        curr = 0
        for num in nums:
            if num - 1 not in nums:
                curr = num 
                count = 1
                while curr + 1 in nums:
                    curr = curr + 1 
                    count += 1
            if count > best_count:
                best_count = count 
        return best_count

        
        