class Solution(object):
    def nextGreaterElements(self, nums):
        stack=[]
        
        n=len(nums)
        ret=[0]*(n)
        for i in range((2*len(nums))-1,-1,-1):
            while(len(stack)!=0) and stack[-1]<=nums[i%n] :
                stack.pop()
            if len(stack)==0:
                ret[i%n]=-1
                stack.append(nums[i%n])
            else:
                ret[i%n]=stack[-1]
                stack.append(nums[i%n])
        return ret
            


        """
        :type nums: List[int]
        :rtype: List[int]
        """
        