class Solution {
public:
    bool isPalindrome(int x) {
        long int a=0;
        int y=x;
        if(x<0)
        {
            return false;
        }
        while(y)
        {
            a=(a*10)+(y%10);
            y/=10;
        }
        if(a==x)
        {
            return true;
        }
        return false;
    }
};