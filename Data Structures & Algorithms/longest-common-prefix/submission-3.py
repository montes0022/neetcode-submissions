class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        answer = strs[0]
        length = len(answer)

        for i in range(1, len(strs)):
            word = strs[i]

            if i == 0 and answer[0]!=word[0]:
                return ""

            while i < len(answer) and i < len(word):
                if answer[i] == word[i]:
                    i+=1
                else:
                    answer = answer[:i]
                

        return answer
        