class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        n = len(nums)
        k = k % n

        # Reverse the entire array
        nums.reverse()

        # Reverse the first k elements
        nums[:k] = reversed(nums[:k])

        # Reverse the remaining elements
        nums[k:] = reversed(nums[k:])

# Time Complexity: O(n) - Each reversal processes part of the array.
# Space Complexity: O(n) - Python creates temporary lists for the slices.
# Instead of moving elements one by one, use three reversals:
# 1. Reverse the entire array.
# 2. Reverse the first k elements.
# 3. Reverse the remaining elements.
# Suppose the array has 7 elements and k = 10.

# Rotating 7 times brings us back to the original array. So rotating 10 times is the same as rotating 3 times.
#[10 % 7 = 3]