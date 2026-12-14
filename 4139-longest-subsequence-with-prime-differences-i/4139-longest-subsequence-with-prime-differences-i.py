class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        n = len(nums)
        # Precompute prime numbers
        is_prime = [True] * n
        is_prime[0] = False

        if n > 1:
            is_prime[1] = False

        for p in range(2, int((n - 1) ** 0.5) + 1):
            if is_prime[p]:
                for multiple in range(p * p, n, p):
                    is_prime[multiple] = False

        # Dynamic programming
        dp = [1] * n
        answer = 1

        for i in range(n):
            for j in range(i):
                if is_prime[i - j]:
                    dp[i] = max(dp[i], dp[j] + 1)

            answer = max(answer, dp[i])

        return answer
 