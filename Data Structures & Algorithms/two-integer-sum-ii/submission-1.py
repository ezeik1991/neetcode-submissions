class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        seen = {}
        for i, num in enumerate(numbers):
            if target - num in seen:
                return [
                    min(i, seen[target - num]) + 1,
                    max(i, seen[target - num]) + 1
                ]
            seen[num] = i
        return []
        