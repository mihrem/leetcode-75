import heapq

class Solution:
    def maxScore(self, nums1, nums2, k):
        pairs = []

        for i in range(len(nums1)):
            pairs.append((nums2[i], nums1[i]))

        pairs.sort(reverse=True)

        heap = []
        total = 0
        best = 0

        for b, a in pairs:
            heapq.heappush(heap, a)
            total += a

            if len(heap) > k:
                total -= heapq.heappop(heap)

            if len(heap) == k:
                score = total * b
                best = max(best, score)

        return best