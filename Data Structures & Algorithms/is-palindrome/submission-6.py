class Solution:
    def isPalindrome(self, s: str) -> bool:
        if len(s) < 2:
            return True
        i = 0
        j = len(s) - 1
        while i <= j:
            while not s[i].isalnum() and i < len(s) - 1:
                print(i)
                i += 1
            while not s[j].isalnum() and j > -1:
                j -= 1
            if not s[i].lower() == s[j].lower():
                return False
            i += 1
            j -= 1
        return True 
        