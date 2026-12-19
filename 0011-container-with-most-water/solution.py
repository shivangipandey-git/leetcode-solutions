class Solution:
    def maxArea(self, height: list[int]) -> int:
        best = 0
        left = 0
        right = len(height)-1
        while left < right:
            length = min(height[left], height[right])
            area = (right-left) * length
            best = max(best, area)

            if length == height[left]:
                left += 1
            else:
                right -= 1
        return best