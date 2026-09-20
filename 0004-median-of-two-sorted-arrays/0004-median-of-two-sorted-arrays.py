class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        c= nums1+nums2
        c.sort()
        d=len(c)//2
        if len(c)%2 ==0:
            return(float((c[d-1]+c[d])/2.0))
        else:
            return float(c[d])

        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: float
        """
        