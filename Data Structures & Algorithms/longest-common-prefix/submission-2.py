class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""

        res = ""
        i = 0
        while i < len(strs[0]):
            temp = res
            temp += strs[0][i]

            j = 0
            while j < len(strs):
                if i >= len(strs[j]) or strs[j][i] != temp[-1]:
                    return res
                j += 1
            
            res = temp
            i += 1
        
        return res
