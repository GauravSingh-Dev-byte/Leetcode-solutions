class Solution(object):
    def findDisappearedNumbers(self, nums):
        ret=[]
        for x in nums:
            t=abs(x)
            if nums[t-1]>0:
                nums[t-1]=-nums[t-1] 
        for i in range (1,len(nums)+1):
            if nums[i-1]>0:
                ret.append(i)
        return ret
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        