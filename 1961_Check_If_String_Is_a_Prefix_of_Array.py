# Leetcode 1961 : Check If String Is a Prefix of Array
# Difficulty : Easy

class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        return s in accumulate(words)