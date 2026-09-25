class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import defaultdict
        result_dict = defaultdict(list)
        for string in strs:
            result_dict[''.join(sorted(string))] += [string]
        return list(result_dict.values())

        