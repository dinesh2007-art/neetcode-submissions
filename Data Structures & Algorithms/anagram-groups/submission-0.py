class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res= defaultdict(list)
        for s in strs:
            soerteds=''.join(sorted(s))
            res[soerteds].append(s)
        return list(res.values())