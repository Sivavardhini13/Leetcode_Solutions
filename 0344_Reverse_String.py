# Leetcode 344 : Reverse String
# Difficulty : Easy

class Solution:
    def reverseString(self, s: list[str]) -> None:
        s.reverse()
        
        '''
        l, r = 0, len(s) - 1
        while l < r:
            s[l]. s[r] = s[r], s[l]
            l += 1
            r -= 1
        '''