class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack = []
        res = [-1] * len(nums1)
        hashmap = {val: idx for idx, val in enumerate(nums1)}

        for i in range(len(nums2) - 1, -1, -1):
            curr = nums2[i]
            while stack and stack[-1] <= curr:
                stack.pop()

            if curr in hashmap and stack:
                res[hashmap[curr]] = stack[-1]

            stack.append(curr)

        return res