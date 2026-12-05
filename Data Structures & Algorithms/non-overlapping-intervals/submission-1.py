class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # intervals: [[1 2] [2 4] [1 4]]
        #        [   ]
        #            [       ]
        #        [           ]
        # ---+---+---+---+---+---+--->
        #    0   1   2   3   4   5
        # sorted: [[1 2] [1 4] [2 4]]
        #        [   ]
        #        [           ]
        #            [       ]
        # ---+---+---+---+---+---+--->
        #    0   1   2   3   4   5
        # intervals: [[3 4] [1 4] [2 3]]
        # sorted: [[1 4] [2 3] [3 4]]
        #        [           ]
        #            [  ] 
        #                [       ]
        # ---+---+---+---+---+---+--->
        #    0   1   2   3   4   5
        # Time: O(n log n) | Space: O(1)
        intervals.sort()
        n = len(intervals)
        i = 0
        count = 0

        for j in range(1, n):
            if intervals[i][1] <= intervals[j][0]:
                i = j
            else:
                count += 1
                if intervals[i][1] > intervals[j][1]:
                    i = j

        return count
