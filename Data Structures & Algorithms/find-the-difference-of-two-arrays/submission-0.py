class Solution:
    def findDifference(self, nums1: List[int], nums2: List[int]) -> List[List[int]]:
        a = []
        b = []

        ns1 = set(nums1)
        ns2 = set(nums2)
        nums1 = list(ns1)
        nums2 = list(ns2)

        for num in nums1:
            if num not in ns2:
                a.append(num)

        for num in nums2:
            if num not in ns1:
                b.append(num)

        return [a, b]
        