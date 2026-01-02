import random
class node:
    def __init__(self,data):
        self.data=data
        self.next=None  #for linked list
        self.left = None    #for binary tree
        self.right = None   #for binary tree

class LinkedList:
    def __init__(self):
        self.head = None
    
    def append(self,data):
        new_node = node(data)
        
        if not self.head:
            self.head = new_node
            return

        temp = self.head  #setting temp to head
        while temp.next:    #traversing to last node
            temp = temp.next
        temp.next = new_node    #linking new node at the end

    def bubble_sort(self):
        if not self.head:   #empty linked list
            return self.head
        
        swapped = True
        while swapped:
            swapped = False
            current = self.head #like for i=0; current = head
            while current.next: #traversing till second last node
                if current.data > current.next.data:  #comparing current and next node data
                    current.data, current.next.data = current.next.data, current.data #swapping data
                    swapped = True
                current = current.next  #like i++
        return self.head
        
    def display(self):
        temp = self.head
        while temp:
            print(temp.data , end = "->")
            temp = temp.next
        print("None")

class binary_tree:
    def __init__(self):
        self.root = None
    
    def insert_bst(self,data):
        if self.root is None:
            self.root = node(data)
            return
            
        if data<self.root.data:
            self.root.left = self._insert_helper(self.root.left, data)
        else:
            self.root.right = self._insert_helper(self.root.right, data)
    
    def _insert_helper(self, current, data):
        if current is None:
            return node(data)
        
        if data < current.data:
            current.left = self._insert_helper(current.left, data)
        else:
            current.right = self._insert_helper(current.right, data)
        
        return current
    
    def display_inorder(self, root):
        if root:
            self.display_inorder(root.left)
            print(root.data, end=" ")
            self.display_inorder(root.right)

if __name__ == "__main__":
    ll = LinkedList()
    bst = binary_tree()
    root = None
    for i in range(20):
        ll.append(random.randint(1,100))
        root = bst.insert_bst(random.randint(1,100))
        
    ll.display()
    ll.head = ll.bubble_sort()
    ll.display()
    print("Inorder Traversal of BST:")
    bst.display_inorder(bst.root)