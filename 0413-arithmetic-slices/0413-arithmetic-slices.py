class Solution(object):
    def numberOfArithmeticSlices(self, nums):
        if len(nums)<3:
            return 0
        c=2
        s=0
        d=nums[1]-nums[0]
        for i in range(2,len(nums)):
            if nums[i]-nums[i-1]==d:
                c+=1
                if c==3:
                    s+=1
                elif c>3:
                    s+=c-2
            else:
                d=nums[i]-nums[i-1]
                c=2
        return s
        """
        :type nums: List[int]
        :rtype: int
        """
        