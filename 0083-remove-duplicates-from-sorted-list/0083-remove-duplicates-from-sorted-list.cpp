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
    ListNode* deleteDuplicates(ListNode* head) {
        if(head==NULL)
        {
            return NULL;
        }
        ListNode* prev=head;
        ListNode* t=head->next;
        while(t!=NULL)
        {
            if(prev->val==t->val)
            {
                prev->next=t->next;
                t=t->next;
            }
            else
            {
                t=t->next;
                prev=prev->next;
            }
        }
        return head;
    }
};