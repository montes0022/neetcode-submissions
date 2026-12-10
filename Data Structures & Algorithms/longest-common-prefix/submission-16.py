class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""

        first = strs[0]

        for i in range(1, len(strs)):
            word = strs[i]
            x = 0
            while (x < len(word) and x<len(first)) and first[x] == word[x]:
                x+=1

            first = first[:x]
        return first
        