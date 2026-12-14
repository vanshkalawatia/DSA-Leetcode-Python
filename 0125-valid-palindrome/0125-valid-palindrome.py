class Solution:
    def isPalindrome(self, s: str) -> bool:
        news = ("".join(ch for ch in s if ch.isalpha() or ch.isdigit())).lower()
        if news[::] == news[::-1]:
            return True
        
        return False

        
        