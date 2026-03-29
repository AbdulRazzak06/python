class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class SLL:
    def __init__(self):
        self.head = None
    def insert(self, data):
        new_node=Node(data)
        if(self.head==None):
            self.head=new_node
            return
        current=self.head
        while(current.next):
            current=current.next
        current.next=new_node

    def reverse(self):
        current = self.head
        prev = None
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev
    def display(self):
        current=self.head
        while(current):
            print(current.data,end="->")
            current=current.next
        print("None")
    def begining(self,data):
        new_node=Node(data)
        new_node.next = self.head
        self.head = new_node
    def at_position(self,data,position):
        new_node=Node(data)
        if position==0:
            self.begining(data)
            return
        current=self.head
        count=0
        while current is not None and count < position-1:
            current=current.next
            count+=1
        if current==None:
            print("Invalid position")
            return
        new_node.next=current.next
    def at_end(self,data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
        current.next = new_node
    def delete_at_end(self):
        if self.head is None:
            print("List is empty")
        current=self.head
        while(current.next.next):
            current = current.next
        current.next = None
    def delete_at_begin(self):
        if self.head is None:
            print("List is empty")
        self.head = self.head.next
    def delete_position(self,position):
        if self.head is None:
            print("List is empty")
        if(position==0):
            self.head = self.head.next
            return
        count=0
        prev=None
        current=self.head
        while current is not None and count < position:
            prev=current
            current=current.next
            count+=1
        prev.next=current.next
        current=None
    def by_value(self,value):
        if self.head.data==value:
            self.head=self.head.next
            print("Value deleted")
        current=self.head
        while(current.next):
            if current.data==value:
                temp=current.next.next
                current.next=temp
                print("Value deleted")
                return
        current=current.next

    def remove_duplicates(self):
        if self.head is None:
            print("List is empty")
            return
        current = self.head
        seen = set()
        previous = None
        while current:
            if current.data in seen:
                previous.next = current.next
            else:
                seen.add(current.data)
                previous = current
            current = current.next
    def remove_two_after_position(self,pos):
        if self.head is None:
            print("List is empty")
            return
        current = self.head
        count = 0
        while current is not None and count < pos-1:
            current = current.next
            count += 1
        if current is None or current.next is None:
            print("Position out of bounds")
            return
        first_to_remove = current.next
        second_to_remove = first_to_remove.next
        current.next = second_to_remove.next if second_to_remove else None
    def common_elements(self,other):
        p1 = self.head
        p2 = other.head
        c=0
        while p1 and p2:
            if p1.data == p2.data:
                c+=1
                p1 = p1.next
                p2 = p2.next
            elif p1.data < p2.data:
                p1 = p1.next
            else:
                p2 = p2.next
        return c
s1=SLL()
s1.insert(10)
s1.insert(10)
s1.insert(20)
s1.insert(30)
s1.insert(30)
s1.insert(40)
s1.insert(40)
s1.insert(50)
s2=SLL()
s2.insert(10)
s2.insert(10)
s2.insert(25)
s2.insert(30)
s2.insert(40)
s1.display()
s2.display()
print("Common elements:",s1.common_elements(s2))
s1.remove_two_after_position(3)
s1.display()
s1.remove_duplicates()
s1.display()
print(105*"-")