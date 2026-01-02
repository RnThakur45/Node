📌 Linked List and Binary Search Tree Using a Shared Node Class

This project demonstrates how to reuse a single node class to implement two different data structures:

    Singly Linked List (with Bubble Sort)

    Binary Search Tree (BST) (with Inorder Traversal)

It also shows how to work with random data and basic traversal and sorting algorithms.

📂 Project Structure
.
├── main.py   # Contains Linked List, BST, and execution logic
├── README.md

🧱 Node Class (Reusable)

The node class is designed to work for both data structures:

class node:
    def __init__(self, data):
        self.data = data
        self.next = None    # For Linked List
        self.left = None    # For Binary Tree
        self.right = None   # For Binary Tree


next → used in Linked List

left, right → used in Binary Tree

🔗 Linked List Implementation
Features

    Append elements to the end

    Sort using Bubble Sort

    Display the list

Methods
    Method	Description
    append(data)	Adds a node at the end
    bubble_sort()	Sorts the linked list
    display()	Prints the list
    Example Output
    34->78->12->56->9->None
    9->12->34->56->78->None


⏱ Time Complexity (Bubble Sort): O(n²)
📦 Space Complexity: O(1)

🌳 Binary Search Tree (BST) Implementation
Features

    Insert nodes following BST rules

    Display elements using Inorder Traversal

BST Rule
    Left Subtree  <  Root  <  Right Subtree

Methods
    Method	Description
    insert_bst(data)	Inserts data into BST
    _insert_helper()	Recursive insert helper
    display_inorder(root)	Prints sorted BST
    Inorder Traversal Output
    5 12 23 34 45 67 89


✔ Inorder traversal of a BST always produces sorted output.

▶️ Program Execution

In the main block:

    Random values are inserted into:

    Linked List

    Binary Search Tree

    Linked List is displayed before and after sorting

    BST is displayed using inorder traversal