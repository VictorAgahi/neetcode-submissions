class Solution:
    def makesquare(self, matchsticks: list[int]) -> bool:
        total = sum(matchsticks)
        if not matchsticks or total % 4 != 0:
            return False

        target = total // 4
        sticks = sorted(matchsticks, reverse=True)
        if sticks[0] > target:
            return False

        sides = [0] * 4

        def backtrack(index: int) -> bool:
            if index == len(sticks):
                return all(side == target for side in sides)

            stick = sticks[index]
            for i in range(4):
                if sides[i] + stick <= target:
                    sides[i] += stick
                    if backtrack(index + 1):
                        return True
                    sides[i] -= stick
                if sides[i] == 0:
                    break

            return False

        return backtrack(0)