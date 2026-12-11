from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) == 1:
            return [[strs[0]]]
        grouped = defaultdict(list)
        for word in strs:
            key = tuple(sorted(word))
            grouped[key].append(word)
        return list(grouped.values())