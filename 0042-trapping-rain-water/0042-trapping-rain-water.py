class Solution(object):
    def trap(self, height):
        l=0
        r=len(height)-1
        lmax,rmax,ans=0,0,0
        while(l<r):
            lmax=max(lmax,height[l])
            rmax=max(rmax,height[r])
            if(lmax<rmax):
                ans+=lmax-height[l]
                l+=1
            else:
                ans+=rmax-height[r]
                r-=1
        return ans
        # lmax,rmax=[height[0]],[height[-1]]
        # ret=0
        # for x in height[1:]:
        #     lmax.append(max(lmax[-1],x))
        # for i in range(len(height)-2,-1,-1):
        #     rmax.append(max(rmax[-1],height[i]))
        # rmax.reverse()
        # i=0
        # for x in height:
        #     ret=ret+min(lmax[i],rmax[i])-x
        #     i+=1
        # return ret


        """
        :type height: List[int]
        :rtype: int
        """
        