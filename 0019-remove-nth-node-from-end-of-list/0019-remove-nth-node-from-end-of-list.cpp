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
    ListNode* removeNthFromEnd(ListNode* head, int n) {
        ListNode* f=head;
        ListNode* s=head;
        while (n>0)
        {
            s=s->next;
            n-=1;
        }
        if(s==NULL)
        {
            head=head->next;
            return head;
        }
        while(s->next!=NULL)
        {
            s=s->next;
            f=f->next;
        }
        f->next=f->next->next;
        return head;
        

        /*int c=0;
        ListNode* t=head;
        while (t!=NULL)
        {
            c+=1;
            t=t->next;
        }
        c-=n;
        if (c==0)
        {
            head=head->next;
            return head;
        }
        t=head;
        while(c>0)
        {
            if(c==1)
            {
                t->next=t->next->next;
                break;
            }
            t=t->next;
            c-=1;

        }
        return head;*/
        
    }
};