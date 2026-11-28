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
    ListNode* reverseBetween(ListNode* head, int left, int right) {
        ListNode dummy(0);
        dummy.next = head;

        ListNode* s = &dummy;

        // Reach the node immediately before the reversal section
        for(int i = 1; i < left; i++)
        {
            s = s->next;
        }

        ListNode* t = s->next;
        ListNode* e = nullptr;

        // Node immediately after the reversal section
        ListNode* temp = t;
        for(int i = 0; i < right-left+1; i++)
        {
            temp = temp->next;
        }
        e = temp;

        // Reverse the sublist
        int c = right-left+1;

        while(c != 0)
        {
            ListNode* n = t->next;
            t->next = e;
            e = t;
            t = n;
            c--;
        }

        s->next = e;

        return dummy.next;
    }
};