class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
class Linkedlist:
    def __init__(self):
        self.head = None
    def insert_at_beg(self,data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
    def insert_at_end(self,data):
        new_node = Node(data)
        if self.head == None:
            self.head = new_node
            new_node.next = None
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node
    def insert_at_pos(self,data,pos):
        new_node = Node(data)
        # Case - 1 : Begining
        if pos == 1:
            new_node.next = self.head
            self.head = new_node
            return
    
        temp = self.head
        count = 1
    
        while temp and count < pos - 1:
            temp = temp.next
            count += 1
    
        # If position is invalid
        if temp is None:
            print("Invalid position")
            return
    
        # Case 2: Insert in middle or end
        new_node.next = temp.next
        temp.next = new_node

    def display(self):
        temp = self.head
        while temp:
            print(temp.data,end="→")
            temp = temp.next
        print("None")
obj = Linkedlist()
obj.insert_at_beg(50)
obj.insert_at_beg(500)
obj.insert_at_beg(5000)
obj.insert_at_beg(50000)
obj.insert_at_beg(500000)
obj.insert_at_beg(5000000)
#obj.insert_at_pos(100,1)
obj.insert_at_end(650)
obj.insert_at_pos(500,4)
obj.display()