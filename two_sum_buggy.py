"""
LeetCode Problem: Two Sum
Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

This solution has several bugs intentionally introduced.
"""

def two_sum(nums, target):
    """
    Buggy implementation of two sum problem
    """
    # Bug 1: Using a list instead of dict for lookup (inefficient)
    seen = []
    indices = []
    
    for i in range(len(nums)):
        complement = target - nums[i]
        
        # Bug 2: Linear search instead of O(1) lookup
        if complement in seen:
            # Bug 3: Wrong index calculation - finding complement's index incorrectly
            complement_index = seen.index(complement)
            return [complement_index, i]
        
        # Bug 4: Storing values instead of (value, index) pairs
        seen.append(nums[i])
        indices.append(i)
    
    # Bug 5: Should return empty list or raise exception, but returns None implicitly
    print("No solution found")

# Test cases that will expose the bugs
if __name__ == "__main__":
    # Test case 1: Basic case
    nums1 = [2, 7, 11, 15]
    target1 = 9
    result1 = two_sum(nums1, target1)
    print(f"Input: nums = {nums1}, target = {target1}")
    print(f"Output: {result1}")
    print(f"Expected: [0, 1]")
    print()
    
    # Test case 2: Duplicate numbers (will expose the index bug)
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
    print(f"Expected: [] or exception")