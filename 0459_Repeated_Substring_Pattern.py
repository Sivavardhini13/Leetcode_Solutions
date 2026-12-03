# Leetcode 459 : Repeated Substring Pattern
# Difficulty : Easy

class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        return s in (s+s)[1:-1]