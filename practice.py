class Node:
    def __init__(self,value):
        self.value = value
        self.next = None


class linkedList:
    def __init__(self,value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1

    def print_list(self):
        temp = self.head
        while temp is not None:
            print(temp.value)
            temp = temp.next

    def append(self,value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.length += 1
    
    def pop(self):
        if self.length == 0:
            return None
        temp = self.head
        pre = self.head
        while(temp.next):
            pre = temp
            temp = temp.next
        self.tail = pre
        self.tail.next = None
        self.length -= 1
        if self.length == 0:
            self.head = None
            self.tail = None
        return temp.value
    
    def prepend(self,value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node
            self.length += 1
            return True
            
        
                 

my_linkedList = linkedList(2)
my_linkedList.append(3)



# #(2) Items - returns 2 Node
# print(my_linkedList.pop())
# # (1) Items - returns None
# print(my_linkedList.pop())

# #(0)Items - Return None
# print(my_linkedList.pop())

my_linkedList.prepend(1)

my_linkedList.print_list()

