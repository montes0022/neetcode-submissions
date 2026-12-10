class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        answer = ''
        length = len(answer)

        for i in range(1, len(strs)):
            word = strs[i]

            while i < len(answer) and i < len(word):
                if answer[i] == word[i]:
                    i+=1
                else:
                    answer = answer[:i]
                

        return answer
        