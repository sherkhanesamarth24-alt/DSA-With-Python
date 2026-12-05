
def can_jump(nums):

    max_reach = 0

    for i in range(len(nums)):

        # If current index is unreachable
        if i > max_reach:
            return False

        # Update maximum reachable position
        max_reach = max(max_reach, i + nums[i])

        # If last index is reachable
        if max_reach >= len(nums) - 1:
            return True

    return True


nums = [2, 3, 1, 1, 4]

result = can_jump(nums)

print("Can Reach Last Index:", result)
