class Solution(object):
    def twoSum(self, numbers, target):
        a=0
        b=len(numbers)-1
        while(a<b and numbers[a]+numbers[b]!=target):
            if(numbers[a]+numbers[b]>target):
                b-=1
            else:
                a+=1
        return [a+1,b+1]
        """
        :type numbers: List[int]
        :type target: int
        :rtype: List[int]
        """
        