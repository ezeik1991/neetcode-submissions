class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0 , len(nums) -  1
        while l < r:
            mean = l + (r - l) // 2
            if nums[mean] < nums[r]:
                r = mean
            else:
                l = mean + 1
        
        return nums[l]
            
        

        