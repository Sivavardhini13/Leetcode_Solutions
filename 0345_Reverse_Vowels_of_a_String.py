# Leetcode 345 : Reverse Vowels of a String
# Difficulty : Easy

class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = [i for i in s if i in "aeiouAEIOU"]
        res = [i if i not in "aeiouAEIOU" else vowels.pop() for i in s]
        return "".join(res)