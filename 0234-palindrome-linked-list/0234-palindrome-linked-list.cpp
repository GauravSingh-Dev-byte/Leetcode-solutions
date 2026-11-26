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
    bool isPalindrome(ListNode* head) {
        ListNode* f=head;
        ListNode* s=head;
        while(f!=NULL && f->next!=NULL)
        {   
            s=s->next;
            f=f->next->next;
        }
        ListNode* prev = NULL;
        ListNode* curr = s;
        while(curr != NULL)
        {
            ListNode* nextNode = curr->next;
            curr->next = prev;
            prev = curr;
            curr = nextNode;
        }
        s=head;
        while(prev!=NULL)
        {
            if(s->val!=prev->val)
            {
                return false;
            }
            s=s->next;
            prev=prev->next;

        }
        return true;
        
    }
};