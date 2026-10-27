class Solution(object):
    def longestConsecutive(self, nums):
        if len(nums)==0:    #EDGE CASE HANDLER
            return 0

        nums=list(set(nums))    #ELIMINATING REPEATING ELEMENTS
        nums.sort()
        t=1
        m=1

        #MAIN LOGIC
        for i in range(1,len(nums)):
            if nums[i]-nums[i-1]==1:
                t+=1 
            else:
                m=max(t,m)
                t=1
                
        return max(m,t)
        """
        :type nums: List[int]
        :rtype: int
        """
        