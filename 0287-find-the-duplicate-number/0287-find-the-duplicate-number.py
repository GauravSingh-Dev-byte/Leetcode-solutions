class Solution(object):
    def findDuplicate(self, nums):
        sp=nums[0]
        fp=nums[0]
        while True:
            sp=nums[sp]
            fp=nums[nums[fp]]
            if sp==fp:
                break
        sp=nums[0]
        while sp!=fp:
            sp=nums[sp]
            fp=nums[fp]

        return sp

        """
        :type nums: List[int]
        :rtype: int
        """
        