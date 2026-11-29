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
    ListNode* rotateRight(ListNode* head, int k) {
        if(head==NULL)
        {
            return NULL;
        }
        if (k==0)
        {
            return head;
        }
        ListNode* t=head;
        int c=0;
        ListNode* last=t;
        while(t!=NULL)
        {
            c++;
            last=t;
            t=t->next;
        }
        if(c==1 || k%c==0)
        {
            return head;
        }
        k%=c;
        c=c-k-1;
        t=head;
        while(c>0)
        {
            t=t->next;
            c-=1;
        }
        ListNode* t1=t->next;
        t->next=NULL;
        last->next=head;
        return t1;
        
    }
};