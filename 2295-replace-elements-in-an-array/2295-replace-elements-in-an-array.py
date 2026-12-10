class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        # Hash Map + Simulation
        index_map = {
            num: i for i, num in enumerate(nums)
        }
        for old_value, new_value in operations:
            index = index_map[old_value]
            nums[index] = new_value
            index_map[new_value] = index

        return nums
