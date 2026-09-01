class Solution(object):
    def searchInsert(self, nums, target):
        b=0
        e=len(nums)-1
        m=int((b+e)/2)
        while nums[m]!=target and b<=e:
            if nums[m]>target:
                e=m-1
            else:
                b=m+1
            m=int((b+e)/2)
        if nums[m]==target:
            return m
        else:
            return m+1

        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        