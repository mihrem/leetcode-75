import heapq

class Solution:
    def totalCost(self, costs, k, candidates):
        left_heap = []
        right_heap = []

        left = 0
        right = len(costs) - 1
        total = 0

        for i in range(candidates):
            if left <= right:
                heapq.heappush(left_heap, (costs[left], left))
                left += 1

        for i in range(candidates):
            if left <= right:
                heapq.heappush(right_heap, (costs[right], right))
                right -= 1

        for i in range(k):
            if not right_heap or (
                left_heap and left_heap[0] <= right_heap[0]
            ):
                cost, index = heapq.heappop(left_heap)

                if left <= right:
                    heapq.heappush(left_heap, (costs[left], left))
                    left += 1

            else:
                cost, index = heapq.heappop(right_heap)

                if left <= right:
                    heapq.heappush(right_heap, (costs[right], right))
                    right -= 1

            total += cost

        return total