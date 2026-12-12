class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # Greedy
        bravendil = nums

        first = 0
        second = 0

        for num in bravendil:
            value = abs(num)

            if value > first:
                second = first
                first = value
            elif value > second:
                second = value

        return first * second * 100000
