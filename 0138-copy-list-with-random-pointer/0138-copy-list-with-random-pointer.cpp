/*
// Definition for a Node.
class Node {
public:
    int val;
    Node* next;
    Node* random;
    
    Node(int _val) {
        val = _val;
        next = NULL;
        random = NULL;
    }
};
*/

class Solution {
public:
    Node* copyRandomList(Node* head) {
        if (head==NULL)
        {
            return NULL;
        }
        unordered_map<Node*,Node*> m;
        Node* nh = new Node(head->val);
        Node* t1=head->next;
        Node* t2=nh;
        m[head]=nh;
        while (t1!=NULL)
        {
            Node* tn = new Node(t1->val);
            m[t1]=tn;
            t2->next=tn;
            t1=t1->next;
            t2=t2->next;
        }
        t1=head;
        t2=nh;
        while (t1!=NULL)
        {
            t2->random=m[t1->random];
            t1=t1->next;
            t2=t2->next;
        }

        return nh;
    }
};