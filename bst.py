from collections import deque
class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
def preorder(root):
    if root:
        print(root.data)
        preorder(root.left)
        preorder(root.right)
def inorder(root):
    if root:
        inorder(root.left)
        print(root.data)
        inorder(root.right)
def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.data)
def levelorder(root):
    if not root:
        return 
    q=deque([root])
    while q:
        node=q.popleft()
        print(node.data)
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)
def insert(root,k):
    if not root:
        return Node(k)
    if k<root.data:
        root.left=insert(root.left,k)
    elif k>root.data:
        root.right=insert(root.right,k)
    return root
def search(root,k):
    if not root or root.data==k:
        return root
    if k<root.data:
        return search(root.left,k)
    return search(root.right,k)
def min(root):
    current=root
    while current and current.left:
        current=current.left
    return current
def max(root):
    current=root
    while current and current.right:
        current=current.right
    return current
def delete(root,k):
    if not root:
        return None
    if k<root.data:
        root.left=delete(root.left,k)
    elif k>root.data:
        root.right=delete(root.right,k)
    else:
        if not root.left and not root.right:
            return None
        elif not root.left:
            return root.right
        elif not root.right:
            return root.left
        temp=min(root.right)
        root.data=temp.data
        root.right=delete(root.right,temp.data)
    return root
def height(root):
    if not root:
        return 0
    return 1+max(height(root.left),height(root.right))
def count(root):
    if not root:
        return 0
    return 1+count(root.left)+count(root.right)
def leaf(root):
    if not root:
        return 0
    if not root.left and not root.right:
        return 1
    return leaf(root.left)+leaf(root.right)        
def b(values):
    root=None
    for v in values:
        root=insert(root,v)
    return root
values=list(map(int,input("Enter the valyes").split()))
root=b(values)
print("\nInorder Traversal:", end=" "); inorder(root); print()
print("Preorder Traversal:", end=" "); preorder(root); print()
print("Postorder Traversal:", end=" "); postorder(root); print()
print("Level Order Traversal:", end=" "); levelorder(root); print()