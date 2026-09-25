class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0 , len(nums) -  1
        if nums[l] < nums[r] or len(nums) < 2:
            return nums[l]
        while nums[l] > nums[r]:
            print(l,r )
            mean = (l + r) // 2
            if nums[l] < nums[mean]:
                l = mean
            else:
                r = mean
        
        return nums[l + 1]
            
        

        