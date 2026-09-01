class Solution(object):
    def removeDuplicates(self, nums):
        c=1
        cu=nums[0]
        pp=1
        for x in nums:
            if x!=cu:
                cu=x
                nums[pp]=x
                pp+=1
                c+=1
        return c
        """
        :type nums: List[int]
        :rtype: int
        """
        