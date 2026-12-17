from typing import list

class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        current = set (nums)
        best = 0
        for num in current:
            if num - 1 not in current:
                length = 1
                while num + length in current:
                    length += 1
                best = max(best, length)
        return best