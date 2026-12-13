def two_sum(nums: list[int], target: int) -> list[int] | None:
    """Return the indices of two numbers that add up to target, or None."""
    seen = {}  # value -> index
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i  # stored after the check, so an element is not used twice
    return None


assert two_sum([2, 7, 11, 15], 9) == [0, 1]       # basic
assert two_sum([], 5) is None                     # empty list
assert two_sum([5], 10) is None                   # same element not reused
assert two_sum([1, 2, 3], 100) is None            # no solution
assert two_sum([-3, 4, 3, 90], 0) == [0, 2]       # negative numbers
assert two_sum([-5, -2, -8], -10) == [1, 2]       # all negative
assert two_sum([3, 3], 6) == [0, 1]               # duplicates
assert two_sum([0, 4, 3, 0], 0) == [0, 3]         # zeros

print("All tests passed")
