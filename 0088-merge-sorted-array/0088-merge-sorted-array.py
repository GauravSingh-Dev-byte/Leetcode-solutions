class Solution(object):
    def merge(self, nums1, m, nums2, n):
        i=m-1
        j=n-1
        idx=m+n-1
        while(j>=0):
            if i<0:
                nums1[idx]=nums2[j]
                idx-=1
                j-=1
            elif nums1[i]<=nums2[j]:
                nums1[idx]=nums2[j]
                idx-=1
                j-=1
            else:
                nums1[idx]=nums1[i]
                i-=1
                idx-=1
        """
        :type nums1: List[int]
        :type m: int
        :type nums2: List[int]
        :type n: int
        :rtype: None Do not return anything, modify nums1 in-place instead.
        """
        