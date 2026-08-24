class Solution(object):
    def summaryRanges(self, nums):
        ret=[]
        if nums==[]:
            return ret
        
        s=nums[0]
        i=1
        while i<len(nums):
            if nums[i]!=nums[i-1]+1:
                if s==nums[i-1]:
                    ret.append(str(s))
                else:
                    ret.append("{}->{}".format(s, nums[i-1]))
                s=nums[i]
                i+=1
            else:
                i+=1
        if s==nums[i-1]:
            ret.append(str(s))
        else:
            ret.append("{}->{}".format(s, nums[i-1]))
        return ret

        """
        :type nums: List[int]
        :rtype: List[str]
        """
        