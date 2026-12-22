class Solution {
public:
    int largestRectangleArea(vector<int>& heights) {
        int n = heights.size(); 
        vector<int> right(n,0);
        vector<int> left(n,0);
        stack<int> s;
        for(int i=n-1;i>=0;i--)
        {
            while(s.size()>0 && heights[i]<=heights[s.top()])
            {
                s.pop();
            }
            right[i] = s.empty()?n:s.top();
            s.push(i);
        }
        while(!s.empty())
        {
            s.pop();
        }
        for(int i=0;i<n;i++)
        {
            while(s.size()>0 && heights[i]<=heights[s.top()])
            {
                s.pop();
            }
            left[i] = s.empty()?-1:s.top();
            s.push(i);
        }
        int m=0;
        for(int i=0;i<n;i++)
        {
            m=m>heights[i]*(right[i]-left[i]-1)?m:heights[i]*(right[i]-left[i]-1);
        }
        return m;
    }
};