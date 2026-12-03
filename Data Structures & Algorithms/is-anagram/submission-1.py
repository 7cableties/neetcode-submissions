class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
    
        if (len(s) != len(t)): # aren't same length
            return False
        
        map1 = {}
        map2 = {}

        for ch in s:
            map1[ch] = map1.get(ch, 0) + 1
        for ch in t:
            map2[ch] = map2.get(ch, 0) + 1
        return map1 == map2