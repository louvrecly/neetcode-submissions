class Solution:
    def tribonacci(self, n: int) -> int:
        # n: 3
        # T(3) = T(2) + T(1) + T(0) = 1 + 1 + 0 = 2
        # n: 21
        # T(21) = T(20) + T(19) + T(18)
        # T(20) = T(19) + T(18) + T(17)
        # ...
        # Recursion with Memoization
        # Time: O(n) | Space: O(n)
        memo = {0: 0, 1: 1, 2: 1}  # mapping n -> T(n)

        def dfs(num: int) -> int:
            if num in memo:
                return memo[num]

            memo[num] = dfs(num - 1) + dfs(num - 2) + dfs(num - 3)
            return memo[num]

        return dfs(n)
