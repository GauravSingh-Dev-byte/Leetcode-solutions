class Solution(object):
    def moveZeroes(self, nums):
        s=0
        for i in range(0,len(nums)):
            if nums[i]!=0:
                nums[i],nums[s]=nums[s],nums[i]
                s+=1
        return nums
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        