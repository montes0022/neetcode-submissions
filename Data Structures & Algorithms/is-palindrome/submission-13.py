class Solution:
    def isPalindrome(self, s: str) -> bool:
        l = 0
        r = len(s)-1

        while l < r:
            #while loop skips consective non alnums.
            #skip those characters until you find one that is alphanumeric.
            while l < r and not s[l].isalnum():
                l += 1
            while r > l and not s[r].isalnum():
                r -= 1

            #if you did an if above, and not while, r and l would only have 
            #moved up once. They will be compared below. 
            #you do a while loop to skip over all or any consecutive sequences
            #of characters that are nonalphanumeric.
            if s[l].lower() != s[r].lower():
                return False

            if s[l].lower() == s[r].lower():
                l += 1
                r -= 1

        return True

