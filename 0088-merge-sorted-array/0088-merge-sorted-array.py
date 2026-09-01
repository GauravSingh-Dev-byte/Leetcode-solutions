class Solution(object):
    def merge(self, nums1, m, nums2, n):
        gp=m-1
        pp=len(nums1)-1
        i=n-1
        while i >= 0 and gp>=0:
            if nums2[i]>=nums1[gp]:
                nums1[pp]=nums2[i]
                pp-=1
                i-=1
            else:
                nums1[pp]=nums1[gp]
                pp-=1
                gp-=1
        if i >=0:
            while i>=0:
                nums1[i]=nums2[i]
                i-=1
        return nums1
        """
        :type nums1: List[int]
        :type m: int
        :type nums2: List[int]
        :type n: int
        :rtype: None Do not return anything, modify nums1 in-place instead.
        """
        