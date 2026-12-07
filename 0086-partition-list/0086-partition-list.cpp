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
    ListNode* partition(ListNode* head, int x) {
        ListNode* a = new ListNode(0);
        ListNode* b = new ListNode(0);
        ListNode* t = head;
        ListNode* t1 = a;
        ListNode* t2 = b;
        while(t!=NULL)
        {
            if(t->val >=x )
            {
                b->next= new ListNode(t->val);
                b=b->next;
            }
            else
            {
                a->next = new ListNode(t->val);
                a=a->next;
            }
            t=t->next;
        }
        a->next = t2->next;
        return t1->next;
    }
};