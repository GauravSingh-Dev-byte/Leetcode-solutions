class Solution(object):
    def removeElement(self, nums, val):
        s=0
        for i in range(0,len(nums)):
            if nums[i]!=val:
                nums[s],nums[i]=nums[i],nums[s]
                s+=1
        k=0
        for x in nums:
            if x==val:
                break
            k+=1
        return k


        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        