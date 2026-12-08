class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""

        res = ""
        
        i = 0
        while i < len(strs[0]):
            j = 1
            while j < len(strs):
                if i >= len(strs[j]) or strs[j][i] != strs[0][i]:
                    return res
                j += 1
            
            res += strs[0][i]
            i += 1
        
        return res
