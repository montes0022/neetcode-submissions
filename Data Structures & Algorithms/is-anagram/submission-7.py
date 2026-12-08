class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(t) != len(s):
            return False


        freqS = {}
        freqT = {}


        for i in range(len(s)):
            freqS[s[i]] = 1 + freqS.get(s[i], 0)

        for i in range(len(t)):
            freqT[t[i]] = 1 + freqT.get(t[i], 0)

        if freqT == freqS:
            return True
        else: 
            return False

        
