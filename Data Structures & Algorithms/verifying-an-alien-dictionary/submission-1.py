class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        # w: [dag disk dog] | o: hlabcdefgijkmnopqrstuvwxyz
        # a > i > o | True
        # w: [neetcode neet] | o: worldabcefghijkmnpqstuvxyz
        # c > _ | False
        # w: [dag disk dive diva dog] | o: hlabcdefgijkmnopqrstuvwxyz
        # a > i > o
        # s > v
        # e > a | False
        # char_index_map: {}
        # d a g | d i s k
        # ^       ^ | d = d
        #   ^       ^ | a != i | c[a] < c[i]
        # d i s k | d i v e
        # ^         ^ | d = d
        #   ^         ^ | i = i
        #     ^         ^ | s != v | c[s] < c[v]
        # d i v e | d i v a
        # ^         ^ | d = d
        #   ^         ^ | i = i
        #     ^         ^ | v = v
        #       ^         ^ | e != a | c[e] > c[a] | False
        # Time: O(mn) | Space: O(1)
        char_map = {}  # mapping char -> index
        for i, char in enumerate(order):
            char_map[char] = i

        n = len(words)
        for i in range(n - 1):
            # Compare words[i] vs. words[i + 1]
            m = min(len(words[i]), len(words[i + 1]))
            for j in range(m):
                if words[i][j] != words[i + 1][j]:
                    if char_map[words[i][j]] > char_map[words[i + 1][j]]:
                        return False
                    break

            if words[i].startswith(words[i + 1]):
                return False

        return True
