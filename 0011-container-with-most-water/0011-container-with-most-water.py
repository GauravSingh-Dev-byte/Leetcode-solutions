class Solution(object):
    def maxArea(self, height):
        l,r=0,len(height)-1
        v=0
        while(l<r):
            w=r-l
            h=min(height[l],height[r])
            v=max(v,w*h)
            if height[l]<height[r]:
                l+=1
            else:
                r-=1
        return v

        