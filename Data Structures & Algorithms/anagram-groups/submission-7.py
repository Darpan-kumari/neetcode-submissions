class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strdict = {}
        for s in strs:
            sorted_s = ''.join(sorted(s))
            if sorted_s not in strdict:
                strdict[sorted_s] = []
            strdict[sorted_s].append(s)
        return list(strdict.values())