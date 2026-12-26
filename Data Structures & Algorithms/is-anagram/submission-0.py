class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s) != len(t)):
            return False
        hai_one = {}
        hai_two = {}
        for i in range(len(s)):
            if(s[i] not in hai_one):
                hai_one[s[i]] = 0
            else:
                hai_one[s[i]] += 1
            if(t[i] not in hai_two):
                hai_two[t[i]] = 0
            else:
                hai_two[t[i]] += 1
        return hai_one == hai_two