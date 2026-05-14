def find_target(nums, target):
    """
    Find two numbers in the array that add up to target.
    Returns their indices.
    """
    seen = {}
    
    for i in range(len(nums)):
        complement = target - nums[i]
        
        # Bug 1: Off-by-one error in the condition
        if complement in seen and seen[complement] < i:
            return [seen[complement], i]
        
        # Bug 2: Adding index before checking, causing potential issues
        seen[nums[i]] = i
        
        # Bug 3: Missing the case where complement equals current number
        if complement in seen:
            return [seen[complement], i]
    
    # Bug 4: Should return empty list or None, not [-1, -1]
    return [-1, -1]