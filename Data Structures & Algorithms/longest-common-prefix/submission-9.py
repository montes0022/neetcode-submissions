class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        first = strs[0]
        res = ""

        for i in range(1, len(strs)):
            word = strs[i]
            x = 0
            while x < len(word) and first[x] == word[x]:
                x+=1
               
            
            res = first[:x]
            first = res
                
        return res
        