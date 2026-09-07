class Solution(object):
    def calPoints(self, operations):
        ret=[]
        for i in range(0,len(operations)):
            x=operations[i]
            if x == "C":
                del ret[-1]
            elif x == "D":
                ret.append(ret[-1]*2)
            elif x == "+":
                ret.append(ret[-1]+ret[-2])
            else:
                ret.append(int(x))
        return sum(ret) 
        """
        :type operations: List[str]
        :rtype: int
        """
        