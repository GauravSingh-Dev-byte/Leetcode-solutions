class Solution(object):
    def uniqueOccurrences(self, arr):
        d={}
        for x in arr:
            d[x]=d.get(x,0)+1
        a=[]
        for x in d:
            a.append(d[x])
        s=set(a)
        if(len(s)==len(a)):
            return True
        else:
            return False
        """
        :type arr: List[int]
        :rtype: bool
        """
        