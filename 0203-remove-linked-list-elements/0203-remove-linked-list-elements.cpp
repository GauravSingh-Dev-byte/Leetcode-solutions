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
    ListNode* removeElements(ListNode* head, int val) {
        ListNode* t = head;
        ListNode* p = NULL;
        while (t!=NULL)
        {
            if (t->val == val)
            {
                if (t==head)
                {
                    head=t->next;
                    delete t;
                    t=head;
                }
                else
                {
                    p->next=t->next;
                    delete t;
                    t=p->next;
                }
            }
            else
            {
                p=t;
                t=t->next;
            }
        }
        return head;
    }
};