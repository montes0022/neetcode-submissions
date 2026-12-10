class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        first = strs[0]

        for i in range(1, len(strs)):
            word = strs[i]

            j = 0

            while (j < len(word) and j < len(first)) and word[j] == first[j]:
                j += 1

            first = first[:j]

        return first

        