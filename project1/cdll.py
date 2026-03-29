class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.prev=None
class dcll:
    def __init__(self):
        self.head=None
    def insert_b(self,data):
        node=Node(data)
        if self.head is None:
            self.head=node
            node.next=self.head
            node.prev=self.head
            return
        curr=self.head
        while curr and curr.next is not self.head:
            curr=curr.next
        node.next=self.head
        node.prev=curr
        curr.next=node
        self.head.prev=node
        self.head=node
    
    def display(self):
        if self.head is None:
            print("List is empty.")
            return
        curr = self.head
        while curr.next is not self.head:
            print(curr.data, end=" <-> ")
            curr = curr.next
        print(curr.data,end=" <-> ")
        print("head")
    def insert_e(self,data):
        node=Node(data)
        if self.head is None:
            self.insert_b(data)
            return
        curr=self.head
        while curr.next is not self.head:
            curr=curr.next
        curr.next=node
        node.prev=curr
        node.next=self.head
        self.head.prev=node
    def insert_p(self,data,pos):
        if pos==1:
            self.insert_b(data)
            return
        node=Node(data)
        c=0
        curr=self.head
        while c<pos-1 and curr.next is not self.head:
            curr=curr.next
            c+=1
        node.next=curr.next
        node.prev=curr
        curr.next.prev=node
        curr.next=node
    def del_b(self):
        if self.head is None:
            print("List is Empty")
            return
        if self.head.next is self.head:
            self.head = None
            return

        curr=self.head
        while curr.next is not self.head:
            curr=curr.next
        curr.next=curr.next.next
        self.head.prev=curr
        self.head=self.head.next
    def del_e(self):
        if self.head is None:
            print("List is Empty")
            return
        if self.head.next is self.head:
            self.head = None
            return

        curr=self.head
        while curr.next and curr.next.next is not self.head:
            curr=curr.next
        curr.next=self.head
        self.head.prev=curr
    def del_p(self,pos):
        if pos==1:
            self.del_b()
            return
        c=1
        curr=self.head
        while c<pos-1 and curr.next is not self.head:
            curr=curr.next
            c+=1
        if curr.next is self.head:
            print("Position out of bounds")
            return
        curr.next=curr.next.next
        curr.next.prev=curr
        return
if __name__=="__main__":
    dll=dcll()
    dll.insert_b(10)
    dll.insert_b(20)
    dll.insert_e(5)
    dll.insert_e(1)
    dll.insert_p(15,3)
    print("Doubly Circular Linked List:")
    dll.display()
    print("After deleting from beginning:")
    dll.del_b()
    dll.display()
    print("After deleting from end:")
    dll.del_e()
    dll.display()
    print("After deleting from position 2:")
    dll.del_p(2)
    dll.display()

        