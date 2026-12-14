class Solution:
    def isPalindrome(self, s: str) -> bool:
        news = "".join(ch for ch in s if ch.isalnum())
        ispalin = True
        def helper(left, right):
            nonlocal ispalin
            if left >= right:
                return
            if news[left].lower() != news[right].lower():
                ispalin = False
                return
            helper(left +1, right -1)
        helper(0, len(news) - 1)
        return ispalin


        