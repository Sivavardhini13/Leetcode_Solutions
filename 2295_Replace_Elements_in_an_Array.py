# Leetcode 2295 : Replace Elements in an Array
# Difficulty : Medium

class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        final = {}
        for old, new in reversed(operations):
            final[old] = final.get(new, new)
        return [final.get(old, old) for old in nums]