class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strdict = defaultdict(list)
        for s in strs:
            sorted_s = ''.join(sorted(s))
            strdict[sorted_s].append(s)
        return list(strdict.values())