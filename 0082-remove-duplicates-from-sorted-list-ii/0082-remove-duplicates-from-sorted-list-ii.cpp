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
        unordered_map<int,int> f;
        ListNode* t=head;
        ListNode dummy(0);
        ListNode* b=&dummy;
        b->next=head;
        while(t!=NULL)
        {
            f[t->val]++;
            t=t->next;
        }
        t=head;
        while(t!=NULL)
        {
            if(f[t->val]>1)
            {
                b->next=t->next;
                
                t=t->next;
            }
            else
            {
                b=t;
                t=t->next;
            }
        }
        return dummy.next;
        
    }
};