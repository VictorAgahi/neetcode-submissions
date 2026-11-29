class Solution:
    def find132pattern(self, nums: list[int]) -> bool:
        stack = []
        two = float("-inf")

        for curr in reversed(nums):
            if curr < two:
                return True

            while stack and curr > stack[-1]:
                two = stack.pop()

            stack.append(curr)

        return False