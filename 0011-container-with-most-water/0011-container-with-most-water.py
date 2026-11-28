class Solution:
    def maxArea(self, height: List[int]) -> int:
        left = 0
        right = len(height) - 1
        max_water = 0
        
        while left < right:
            # Calculate the width and the limiting height
            width = right - left
            current_height = min(height[left], height[right])
            
            # Update the maximum area found so far
            max_water = max(max_water, width * current_height)
            
            # Move the pointer with the shorter line inward
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
                
        return max_water
