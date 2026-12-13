# Leetcode 1844 : Replace All Digits with Characters
# Difficulty : Easy

class Solution:
    def replaceDigits(self, s: str) -> str:
        s = list(s)
        for i in range(1, len(s), 2):
            s[i] = chr(ord(s[i-1]) + int(s[i]))
        return "".join(s)