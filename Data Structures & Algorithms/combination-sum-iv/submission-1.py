class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        # nums: [3 1 2] | target: 4
        # sorted: [1 2 3]
        # [1 1 1 1]
        # [1 1 2]
        # [1 2 1]
        # [1 3]
        # [2 1 1]
        # [2 2]
        # [3 1]
        # dp(target) = sum([dp(target - num) for num in nums])
        # Dynamic Programming with Memoization
        # Time: O(target) | Space: O(target)
        memo = {}

        def dp(n: int) -> int:
            if n < 0:
                return 0

            if n in memo:
                return memo[n]

            if n == 0:
                memo[n] = 1
                return memo[n]

            result = 0
            for num in nums:
                result += dp(n - num)

            memo[n] = result
            return memo[n]

        return dp(target)
