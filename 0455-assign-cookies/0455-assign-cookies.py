class Solution(object):
    def findContentChildren(self, g, s):
        g.sort()
        s.sort()
        c=0
        gp=0
        sp=0
        while gp<len(g) and sp<len(s):
            if s[sp]>=g[gp]:
                c+=1
                sp+=1
                gp+=1
            else:
                sp+=1
        return c

        """
        :type g: List[int]
        :type s: List[int]
        :rtype: int
        """
        