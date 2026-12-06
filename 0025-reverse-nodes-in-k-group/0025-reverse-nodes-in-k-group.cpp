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
    ListNode* reverseKGroup(ListNode* head, int k) {
        int c=0;
        ListNode* t = head;
        while(c<k)
        {
            if(t==NULL)
            {
                return head;
            }
            t=t->next;
            c++;
        }
        ListNode* p = reverseKGroup(t,k);
        t=head;
        c=0;
        while(c<k)
        {
            ListNode* n = t->next;
            t->next=p;
            p=t;
            t=n;
            c++;
        }
        return p;

        
    }
};