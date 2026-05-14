"""
LeetCode Problem: Two Sum - CORRECT SOLUTION
Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.
"""

def two_sum(nums, target):
    """
    Correct implementation using hash map for O(n) time complexity
    """
    # Use dictionary to store value -> index mapping
    num_to_index = {}
    
    for i, num in enumerate(nums):
        complement = target - num
        
        # Check if complement exists in our hash map
        if complement in num_to_index:
            # Return the stored index and current index
            return [num_to_index[complement], i]
        
        # Store current number and its index
        num_to_index[num] = i
    
    # If no solution found, return empty list
    return []

# Test cases
if __name__ == "__main__":
    # Test case 1: Basic case
    nums1 = [2, 7, 11, 15]
    target1 = 9
    result1 = two_sum(nums1, target1)
    print(f"Input: nums = {nums1}, target = {target1}")
    print(f"Output: {result1}")
    print(f"Expected: [0, 1]")
    print()
    
    # Test case 2: Duplicate numbers
    nums2 = [3, 3]
    target2 = 6
    result2 = two_sum(nums2, target2)
    print(f"Input: nums = {nums2}, target = {target2}")
    print(f"Output: {result2}")
    print(f"Expected: [0, 1]")
    print()
    
    # Test case 3: No solution case
    nums3 = [1, 2, 3]
    target3 = 7
    result3 = two_sum(nums3, target3)
    print(f"Input: nums = {nums3}, target = {target3}")
    print(f"Output: {result3}")
    print(f"Expected: []")