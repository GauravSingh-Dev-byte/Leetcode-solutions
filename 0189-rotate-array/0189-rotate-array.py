class Solution(object):
    def rotate(self, nums, k):
        if len(nums)==0:
            return []
        k%=len(nums)
        a=[]
        for i in range(len(nums)-k,len(nums)):
            a.append(nums[i])
        for i in range(len(nums)-k):
            a.append(nums[i])
        nums[:]=a
        """
        :type nums: List[int]
        :type k: int
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        