class Solution:
    def firstUniqChar(self, s: str) -> int:
        freq = {}

        for i in range(len(s)):
            freq[s[i]] = 1 + freq.get(s[i], 0)

        j = 0
        for item in freq:
            if freq[item] == 1:
                j = item

        for i in range(len(s)):
            if s[i] == j:
                return i

        return -1

        