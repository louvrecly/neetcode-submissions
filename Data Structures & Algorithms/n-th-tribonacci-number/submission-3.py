class Solution:
    def tribonacci(self, n: int) -> int:
        # Bottom-Up 1-D Dynamic Programming
        # Time: O(n) | Space: O(1)
        values = [0, 1, 1]

        if n < len(values):
            return values[n]

        for _ in range(n - 2):
            temp = sum(values)
            values[0] = values[1]
            values[1] = values[2]
            values[2] = temp

        return values[-1]
