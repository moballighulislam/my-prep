class Node:
    def __init__(self,value):
        self.value = value
        self.next = None

class Linkedlist:
    def __init__(self,value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1

    # print
    def print_list(self):
        temp = self.head
        while temp is not None:
            print(temp.value)
            temp = temp.next
    
    # append
    def append(self,value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.length += 1
        return True
    
    # Pop
    def Pop(self):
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
        return temp
    
    def preappend(self,value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node
        self.length += 1
        return True
    
    def popFirst(self):
        if self.length == 0:
            return None
        temp = self.head
        self.head = self.head.next
        temp.next = None
        self.length -= 1
        if self.length == 0:
            self.tail = None
        return temp 
    
    def get(self,index):
        if index < 0 or index >= self.length:
            return None
        temp = self.head
        for _ in range(index):
            temp = temp.next
        return temp
    
    def set_value(self,index,value):
        if index < 0 or index >= self.length:
            return None
        
        temp = self.get(index)
        if temp:
            temp.value = value
            return True
        return False
                
    def insert(self,index,value):
        if index < 0 or index > self.length:
            return False
        
        if index == 0:
            return self.preappend(value)
        
        if index == self.length:
            return self.append(value)
        
        new_node = Node(value)
        temp = self.get(index-1)
        new_node.next = temp.next
        temp.next = new_node
        self.length += 1
        return True
    
    def remove(self,index):
        if index < 0 or index > self.length:
            return None
        
        if index == 0:
            return self.popFirst()
        if index == self.length - 1:
            return self.pop()
        
        prev = self.get(index - 1)
        temp = prev.next
        prev.next = temp.next
        temp.next = None
        self.length -= 1
        return temp
    
    def reverse(self):
        temp = self.head
        after = temp.next
        before = None
        for _ in range(self.length):
            after = temp.next
            temp.next = before
            before = temp 
            temp = after
        

myLinkedlist = Linkedlist(5)


print("after adding the values")
myLinkedlist.append(6)
myLinkedlist.append(7)
myLinkedlist.append(8)
myLinkedlist.append(9)
myLinkedlist.print_list()

print("initial print")
myLinkedlist.print_list()


print("after set print")

# myLinkedlist.set_value(2,10)
# myLinkedlist.print_list()

# print("pop the value from the LL")
# myLinkedlist.Pop()
# myLinkedlist.print_list()


# print("pre-append")
# myLinkedlist.preappend(4)
# myLinkedlist.print_list()


# print("after pop first")
# myLinkedlist.popFirst()
# myLinkedlist.print_list()


# print("get request")
# print(myLinkedlist.get(2))


print("after insert")
myLinkedlist.insert(3,20)
myLinkedlist.remove(3)
myLinkedlist.print_list()
