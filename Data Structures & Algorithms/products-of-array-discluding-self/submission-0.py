class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total_product = 1
        zeros = 0
        for num in nums:
            if num == 0:
                zeros += 1
            else:
                total_product *= num
        res = []
        if zeros > 1:
            return [0] * len(nums)
        for num in nums:
            if num == 0:
                res.append(int(total_product))
            elif num != 0 and zeros:
                res.append(0)
            else:
                res.append(int(total_product / num))
        return res
            
