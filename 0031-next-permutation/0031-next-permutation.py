class Solution(object):
    def nextPermutation(self, nums):
        p=-1
        for i in range(len(nums)-2,-1,-1):
            if nums[i]<nums[i+1]:
                p=i
                break
        if p == -1:
            nums.reverse()
            return
        for i in range(len(nums)-1,p,-1):
            if nums[i]>nums[p]:
                nums[i],nums[p]=nums[p],nums[i]
                break
        nums[p+1:]=reversed(nums[p+1:])
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        