import heapq
from typing import List


class Solution:

  def maxSumDistinctTriplet(self, x: List[int], y: List[int]) -> int:
    heap = []
    for index, num in enumerate(y):
      heapq.heappush(heap, (-num, index))

    seen_x = set()
    total = 0
    count = 0

    while heap and count < 3:
      neg_val, idx = heapq.heappop(heap)
      val_x = x[idx]
      if val_x not in seen_x:
        seen_x.add(val_x)
        total += -neg_val
        count += 1

    return total if count == 3 else -1