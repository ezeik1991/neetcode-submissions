class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import defaultdict
        num_count = defaultdict(int)
        for num in nums:
            num_count[num] += 1
        res = []
        for (el,c) in sorted(num_count.items(), key=lambda x: - x[1]):
            if k:
                res.append(el)
                k -= 1
        return res


        