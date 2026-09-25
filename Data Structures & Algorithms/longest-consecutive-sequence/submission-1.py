class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        nums = set(nums)
        max_cnt = 1
        for num in nums:
            if num - 1 in nums:
                next
            i = 1
            while num + i in nums:
                i += 1
            max_cnt = max_cnt if max_cnt > i else i

        return max_cnt