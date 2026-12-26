class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strs_copy = []
        hai = {}
        for i in range(len(strs)):
            strs_copy.append("".join(sorted(strs[i])))
        for i in range(len(strs)):
            if (strs_copy[i] in hai):
                temp = hai[strs_copy[i]]
                temp.append(i)
                hai[strs_copy[i]] = temp
            else:
                hai[strs_copy[i]] = [i]
        ans = []
        for item in hai:
            init_list = hai[item]
            temp = []
            for i in range(len(init_list)):
                temp.append(strs[init_list[i]])
            ans.append(temp)
        return ans
