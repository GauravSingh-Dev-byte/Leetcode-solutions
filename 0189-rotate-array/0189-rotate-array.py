class Solution(object):
    def rotate(self, nums, k):
        k%=len(nums)    #simplifying k
        a=[]
        for i in range(len(nums)-k,len(nums)):
            a.append(nums[i])       #putting the last ka elements first
        for i in range(len(nums)-k):
            a.append(nums[i])       #adding the rest of the elements
        nums[:]=a
        """
        :type nums: List[int]
        :type k: int
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        