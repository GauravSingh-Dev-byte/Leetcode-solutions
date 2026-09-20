class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        nums3=[]
        for x in nums1:
            nums3.append(x)
        for x in nums2:
            nums3.append(x)
        nums3.sort()
        n=len(nums3)
        if n%2==0:
            return float((nums3[n//2]+nums3[(n//2)-1]))/2
        else:
            return nums3[n//2]

        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: float
        """
        