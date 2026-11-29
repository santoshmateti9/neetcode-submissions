class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        max_Area = 0
        while left < right:
            Area = (right - left) * min(heights[left],heights[right])
            if Area > max_Area:
                max_Area = Area
            if heights[left] < heights[right]:
                left = left + 1
            else:
                right -=1
        return max_Area 