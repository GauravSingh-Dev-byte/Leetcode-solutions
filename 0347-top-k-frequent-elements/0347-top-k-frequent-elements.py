class Solution(object):
    def topKFrequent(self, nums, k):
        d={}
        for x in nums:
            d[x]=d.get(x,0)+1
        a = sorted(d.items(), key=lambda item: item[1])
        x = []
        for i in a[-k:]:
            x.append(i[0])
        return x

        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        