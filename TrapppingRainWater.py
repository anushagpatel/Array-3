# Formula: Water = min(leftMax,rightMax)-height[i]

# We use two pointers to avoid calculating left and right maximums separately for every element.

class Solution:
    def trap(self, height: List[int]) -> int:
        left = 0
        right = len(height) - 1

        left_max = 0
        right_max = 0
        water = 0

        while left < right:
            # Process the smaller side because it limits the water level
            if height[left] < height[right]:
                left_max = max(left_max, height[left])
                water += left_max - height[left]
                left += 1
            else:
                right_max = max(right_max, height[right])
                water += right_max - height[right]
                right -= 1

        return water

# Time Complexity: O(n) - Each pointer moves through the array once.
# Space Complexity: O(1) - We only use a few variables.