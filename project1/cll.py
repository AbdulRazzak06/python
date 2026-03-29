class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class CLL:
    def __init__(self):
        self.head=None
    def insert_b(self,data):
        node=Node(data)
        if self.head is None:
            self.head=node
            node.next=self.head
            return
        curr=self.head
        while curr and curr.next is not self.head:
            curr=curr.next
        node.next=self.head
        curr.next=node
        self.head=node
    
    def display(self):
        if self.head is None:
            print("List is empty.")
            return
        curr = self.head
        while curr.next is not self.head:
            print(curr.data, end=" -> ")
            curr = curr.next
        print(curr.data,end="->")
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
        node.next=self.head
    def insert_p(self,data,pos):
        if pos==1:
            self.insert_b(data)
        node=Node(data)
        c=0
        curr=self.head
        while c<pos-1 and curr.next is not self.head:
            curr=curr.next
            c+=1
        node.next=curr.next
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
        self.head=self.head.next
    def del_e(self):
        if self.head is None:
            print("List is Empty")
            return
        curr=self.head
        while curr.next.next is not self.head:
            curr=curr.next
        curr.next=self.head
    def del_p(self,pos):
        if pos==1:
            self.del_b()
            return
        c=1
        curr=self.head
        while c<pos-1 and curr.next is not self.head:
            curr=curr.next
            c+=1
        curr.next=curr.next.next
    def by_v(self,val):
        if self.head is None:
            print('List is Empty')
            return
        if self.head.data==val:
            self.del_b()
            return
        x=False
        curr=self.head
        while curr.next is not self.head:
            if curr.next.data==val:
                curr.next=curr.next.next
                x=True
                return
            curr=curr.next
        if x==False:
            print("Value not found:",val)
s=CLL()
s.insert_b(1)
s.insert_b(2)
s.display()
s.insert_b(6)
s.insert_p(5,2)
s.display()
s.del_e()
s.display()
s.insert_b(7)
s.insert_e(9)
s.display()
s.by_v(9)
s.display()
s.del_p(2)
s.display()
s.del_b()
s.display()
s.del_b()
s.del_b()

s.display()