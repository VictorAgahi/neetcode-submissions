class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        A = []
        res = [-1] * len(nums1)
        hashmap = {}

        for index, num in enumerate(nums1):
            hashmap[num] = index

        for index, target in enumerate(nums2):

            while A and A[-1] < target:
                val = A.pop()
                idx = hashmap[val]
                res[idx] = target
            if target in hashmap:
                A.append(target)

        return res
            
            