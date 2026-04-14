"""
LeetCode Problem: Two Sum (with intentional bugs)

Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.
You may assume that each input would have exactly one solution, and you may not use the same element twice.
"""

def twoSum(nums, target):
    """
    Buggy solution for Two Sum problem
    """
    # Bug 1: Starting loop from 1 instead of 0 (missing first element)
    for i in range(1, len(nums)):
        # Bug 2: Starting inner loop from 0 instead of i+1 (allows using same element twice)
        for j in range(0, len(nums)):
            # Bug 3: Using >= instead of == (wrong comparison)
            if nums[i] + nums[j] >= target:
                # Bug 4: Returning values instead of indices
                return [nums[i], nums[j]]
    
    # Bug 5: No return statement for case when no solution found
    # Should return empty list or raise exception

# Test cases
if __name__ == "__main__":
    # Test case 1
    nums1 = [2, 7, 11, 15]
    target1 = 9
    print(f"Input: nums = {nums1}, target = {target1}")
    print(f"Output: {twoSum(nums1, target1)}")
    print(f"Expected: [0, 1]")
    print()
    
    # Test case 2
    nums2 = [3, 2, 4]
    target2 = 6
    print(f"Input: nums = {nums2}, target = {target2}")
    print(f"Output: {twoSum(nums2, target2)}")
    print(f"Expected: [1, 2]")
    print()
    
    # Test case 3
    nums3 = [3, 3]
    target3 = 6
    print(f"Input: nums = {nums3}, target = {target3}")
    print(f"Output: {twoSum(nums3, target3)}")
    print(f"Expected: [0, 1]")