class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        ans=[]
        for x in nums1:
            a=0
            while a<len(nums2):
                if nums2[a]==x:
                    break
                a+=1
            a+=1
            while a<len(nums2):
                if nums2[a]>x:
                    ans.append(nums2[a])
                    break
                a+=1
            else:
                ans.append(-1)
        return ans
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        