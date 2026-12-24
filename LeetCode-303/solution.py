class NumArray:

    def __init__(self, nums: list[int]):
        # Write your initialization logic here
        self.nums = nums
        pass
class NumArray:

    def __init__(self, nums: list[int]):
        self.prefix = [0]
        total = 0

        for i in range(len(nums)):
            total += nums[i]
            self.prefix.append(total)

    def sumRange(self, left: int, right: int) -> int:
        return self.prefix[right + 1] - self.prefix[left]