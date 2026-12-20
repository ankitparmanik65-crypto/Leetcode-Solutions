class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        # Monotonic Stack
        n = len(nums)
        ans = 0
        stack = []

        # 1. Subtract the sum of all subarray minimums
        for right in range(n + 1):
            while stack and (right == n or nums[stack[-1]] >= nums[right]):
                mid = stack.pop()
                left = stack[-1] if stack else -1
                ans -= nums[mid] * (right - mid) * (mid - left)
            stack.append(right)

        stack.clear()

        # 2. Add the sum of all subarray maximums
        for right in range(n + 1):
            while stack and (right == n or nums[stack[-1]] <= nums[right]):
                mid = stack.pop()
                left = stack[-1] if stack else -1
                ans += nums[mid] * (right - mid) * (mid - left)
            stack.append(right)

        return ans