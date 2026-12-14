class Solution {
public:
    ListNode* swapPairs(ListNode* head) {
        ListNode* t=head;
        int c=1;
        while(c<=2){
            if(t==NULL)
            {
                return head;
            }
            t=t->next;
            c++;
        }
        t=head;
        ListNode* n = t->next;
        t->next=swapPairs(n->next);
        n->next=t;
        return n;

    }
};