class Solution(object):
    def thirdMax(self, nums):
        f=max(nums)
        s=min(nums)
        t=s
        if len(set(nums))==2:
            return max(nums)
        for x in nums:
            if x >=f:
                if x==f:
                    pass
                else:
                    t=s
                    s=f
                    f=x
            elif x>=s:
                if s==x:
                    pass
                else:
                    t=s
                    s=x
            elif x>=t:
                t=x
        return t

        """
        :type nums: List[int]
        :rtype: int
        """
        