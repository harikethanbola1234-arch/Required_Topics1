# Node Class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# LinkedList Class
class LinkedList:
    def __init__(self):
        self.head = None
    def insert_at_begining(self,data):
        new_node=Node(data)
        new_node.next=self.head
        self.head=new_node
    def insert_at_position(self,pos,data):
        new_node=Node(data)
        if pos==1:
            new_node.next=self.head
            self.head=new_node
            return
        temp=self.head
        for i in range(pos-2):
            if temp is None:
                print("OOR")
                return
            temp=temp.next
        new_node.next=temp.next
        temp.next=new_node
    def insert_at_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node
    def delete_value(self,data):
        if not self.head:
            print("EMPTY")
            return
        if self.head.data==data:
            self.head=self.head.next
            return
        temp=self.head
        while temp.next:
            if temp.next.data==data:
                temp.next=temp.next.next
                return
            temp=temp.next
    def search(self, data):
        if not self.head:
            print("List is empty")
            return
        temp = self.head
        while temp:
            if temp.data == data:
                print("Element found")
                return
            temp = temp.next
        print("Element not found")

    def display(self):
        if not self.head:
            print("Linked List is empty")
            return
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")
    def count_nodes(self):
        temp=self.head
        count=0
        while temp:
            count+=1
            temp=temp.next
        print(count)
# Sample execution
ll = LinkedList()
ll.insert_at_begining(5)
ll.insert_at_end(10)
ll.insert_at_end(20)
ll.insert_at_end(30)
ll.insert_at_position(2,40)
ll.delete_value(5)
ll.delete_value(20)
ll.search(40)
ll.display()
ll.count_nodes()
