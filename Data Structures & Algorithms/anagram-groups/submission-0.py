class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) == 1:
            return [strs]

        res = {}

        for item in strs:
            temp = "".join(sorted(item))

            if temp in res:
                res[temp].append(item)
            else:
                res[temp] = [item]

        return list(res.values())