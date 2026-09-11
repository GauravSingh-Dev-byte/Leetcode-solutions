class Solution(object):
    def lemonadeChange(self, bills):
        us=[0,0]
        for x in bills:
            if x==5:
                us[0]+=1
            elif x==10:
                if us[0]==0:
                    return False
                else:
                    us[0]-=1
                    us[1]+=1
            else:
                if us[0]>=1 and us[1]>=1:
                    us[0]-=1
                    us[1]-=1
                elif us[0]>=3:
                    us[0]-=3
                
                else:
                    return False
        return True
                    


        """
        :type bills: List[int]
        :rtype: bool
        """
        