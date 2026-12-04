class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map_dict = {}

        for s in strs:
            sorted_val = ''.join(sorted(s))
            if sorted_val not in map_dict:
                map_dict[sorted_val] = []
            map_dict[sorted_val].append(s)

        return list(map_dict.values())
