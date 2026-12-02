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
    ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {
        ListNode* t1 = l1;
        ListNode* t2 = l2;
        int carry=0;
        while(t1!=NULL && t2 != NULL)
        {
            int t=t1->val+t2->val+carry;
            t1->val=t%10;
            carry=(t)/10;
            t1=t1->next;
            t2=t2->next;
        }
        if(t1!=NULL)
        {
            while(t1!=NULL)
            {
                int t=t1->val+carry;
                t1->val=t%10;
                carry=t/10;
                if(carry==0)
                {
                    break;
                }
                t1=t1->next;
            }
        }
        else if(t2!=NULL)
        {
            t1=l1;
            while(t1->next!=NULL)
            {
                t1=t1->next;
            }
            while(t2!=NULL)
            {
                int t = t2->val+carry;
                ListNode* a = new ListNode(t%10);
                t1->next=a;
                carry=t/10;
                t2=t2->next;
                t1=t1->next;
            }
        }
        if(carry!=0)
        {
            t1=l1;
            while(t1->next!=NULL)
            {
                t1=t1->next;
            }
            ListNode* x = new ListNode(carry);
            t1->next = x;
        }
        return l1;
    }
};