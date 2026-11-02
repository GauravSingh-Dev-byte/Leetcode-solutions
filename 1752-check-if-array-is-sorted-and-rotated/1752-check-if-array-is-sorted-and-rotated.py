class Solution(object):
    def check(self, nums):
        x=0
        for i in range(len(nums)):
            if nums[i] > nums[(i+1) % len(nums)]:
                x+=1
        if x>=2:
            return False
        return True


        """
        :type nums: List[int]
        :rtype: bool
        """
        