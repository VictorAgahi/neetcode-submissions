class Solution:
    def putMarbles(self, weights: List[int], k: int) -> int:
        if k <= 1 or len(weights) <= 1:
            return 0
        m = k - 1  
        min_heap = []
        max_heap: list[int] = []

        for i in range(len(weights) - 1):
            pair_sum = weights[i] + weights[i + 1]

            heapq.heappush(min_heap, pair_sum)
            if len(min_heap) > m:
                heapq.heappop(min_heap)

            heapq.heappush(max_heap, -pair_sum)
            if len(max_heap) > m:
                heapq.heappop(max_heap)

        max_score_pairs = sum(min_heap)
        min_score_pairs = -sum(max_heap)

        return max_score_pairs - min_score_pairs