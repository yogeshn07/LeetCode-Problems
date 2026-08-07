class Solution:
    def isPalindrome(self, x: int) -> str:
        x=str(x)
        if x[::1]==x[::-1]:
            return bool(1) 
        else:
            return bool(0)