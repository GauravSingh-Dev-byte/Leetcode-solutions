class Solution(object):
    def resultArray(self, nums):
        arr1=[]
        arr2=[]
        res=[]
        arr1.append(nums[0])
        arr2.append(nums[1])
        for i in range(2,len(nums)):
            if arr1[-1]>arr2[-1]:
                arr1.append(nums[i])
            else:
                arr2.append(nums[i])
        res=arr1+arr2
        return res
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        