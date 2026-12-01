class Solution:
    def isPalindrome(self, s: str) -> bool:
        cut = ''
        for c in s.lower():
            if c.isalnum():
                cut += c
        print(cut, cut[::-1])
        return cut == cut[::-1]