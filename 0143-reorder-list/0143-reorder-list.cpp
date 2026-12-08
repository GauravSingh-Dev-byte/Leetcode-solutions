/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */
class Solution {
public:
    void reorderList(ListNode* head) {
        ListNode* t=head;
        vector<int> x;
        while(t!=NULL)
        {
            x.push_back(t->val);
            t=t->next;
        }
        int a=0;
        int b=x.size()-1;
        t=head;
        int c=0;
        while(t!=NULL)
        {
            if(c%2==0)
            {
                t->val=x[a];
                a++;
            }
            else if(c%2!=0)
            {
                t->val=x[b];
                b--;
            }
            c++;
            t=t->next;
        }
       
    }
};