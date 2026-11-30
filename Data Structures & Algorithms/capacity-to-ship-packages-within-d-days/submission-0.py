from typing import List


class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        def can_ship(cap: int) -> bool:
            needed_days = 1
            current_load = 0

            for w in weights:
                if current_load + w > cap:
                    needed_days += 1
                    current_load = w
                    if needed_days > days:
                        return False
                else:
                    current_load += w

            return True

        low = max(weights)
        high = sum(weights)

        while low < high:
            mid = low + (high - low) // 2
            if can_ship(mid):
                high = mid
            else:
                low = mid + 1

        return low