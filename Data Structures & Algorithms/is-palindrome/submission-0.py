class Solution:
    def isPalindrome(self, s: str) -> bool:
        candidate = "".join(c.lower() for c in s if c.isalnum())
        return candidate == candidate[::-1]
