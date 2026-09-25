class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_area = 0
        i = 0
        j = len(heights) - 1
        cnt = 0
        while i < j:
            length = j - i or 1
            max_area = max(max_area,  length * min(heights[i], heights[j]))
            if heights[i] < heights[j] and i < len(heights):
                i += 1
            elif heights[i] >= heights[j] and j > 0:
                j -= 1

            # cnt += 1
            # if cnt == 20:
            #     break
            # print(i, j, max_area)
        return max_area

        