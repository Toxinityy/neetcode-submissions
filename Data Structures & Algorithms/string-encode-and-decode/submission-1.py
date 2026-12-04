class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for i in strs:
            temp = len(i)
            res += str(temp) + "#" + i
        return res

    def decode(self, s: str) -> List[str]:
        i = 0
        res = []

        while i < len(s):
            delimiter = s.find("#", i)
            length = int(s[i:delimiter])

            start = delimiter + 1
            end = start + length
            
            word = s[start:end]
            res.append(word)
            
            i = end
        return res