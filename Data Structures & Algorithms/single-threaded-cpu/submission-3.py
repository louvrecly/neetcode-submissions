class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        # Time: O(n + log n) | Space: O(n)
        n = len(tasks)
        queue = []

        for i, task in enumerate(tasks):
            heapq.heappush(queue, (task[0], task[1], i))

        min_heap = []
        order = []
        time = queue[0][0]

        while queue or min_heap:
            while queue and time >= queue[0][0]:
                _, process, i = heapq.heappop(queue)
                heapq.heappush(min_heap, (process, i))

            if min_heap:
                process, i = heapq.heappop(min_heap)
                order.append(i)
                time += process
            else:
                time = queue[0][0]

        return order
