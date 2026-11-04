class Solution(object):
    def numberOfArithmeticSlices(self, nums):
        if len(nums)<3: #Edge case-no possible slice
            return 0
        c=2
        s=0
        d=nums[1]-nums[0]
        for i in range(2,len(nums)):    #core logic
            if nums[i]-nums[i-1]==d:
                c+=1        #maintaining consequent streaks
                if c==3:
                    s+=1
                elif c>3:
                    s+=c-2    #each slice of length > 3 adds c-2 new slices
            else:
                d=nums[i]-nums[i-1]
                c=2        #flushing the current streak and resetting 
        return s
        """
        :type nums: List[int]
        :rtype: int
        """
        
