class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""

        if len(strs) == 1:
            return strs[0]
        first = strs[0]
        res = ""

        for i in range(1, len(strs)):
            word = strs[i]
            x = 0
            while (x < len(word) and x<len(first)) and first[x] == word[x]:
                x+=1

            first = first[:x]
            res = first
        return res
        