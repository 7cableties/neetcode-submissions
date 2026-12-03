from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)

        for s in strs:
            key = f"{sorted(s)}" # sorted returns a non-hashable list
            groups[key].append(s)

        return list(groups.values())