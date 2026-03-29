class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
root=Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.right.left = Node(5)
root.right.right = Node(6)
root.left.right = Node(7)
def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)

print("Inorder traversal of the tree:")
inorder(root)
def preorder(root):
    if root:
        print(root.data, end=" ")
        preorder(root.left)
        preorder(root.right)
print("\nPreorder traversal of the tree:")
preorder(root)
def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.data, end=" ")
print("\nPostorder traversal of the tree:")
postorder(root)
def sum1(root):
    if root is not None:
        return root.data + sum1(root.left) + sum1(root.right)
    return 0
print("\nSum of all nodes in the tree:", sum1(root))
def height(root):
    if root is None:
        return -1
    else:
        left_height = height(root.left)
        right_height = height(root.right)
        return max(left_height, right_height) + 1
print("Height of the tree:", height(root))
def count_nodes(root):
    if root is None:
        return 0
    else:
        return 1 + count_nodes(root.left) + count_nodes(root.right)
print("Total number of nodes in the tree:", count_nodes(root))
root1 = Node(1)
root1.left = Node(2)
root1.right = Node(3)
root1.left.left = Node(4)
root1.right.left = Node(5)
root1.right.right = Node(6)
root1.left.right = Node(7)
root2 = Node(1)
root2.left = Node(2)
root2.right = Node(3)
root2.left.left = Node(4)
root2.right.left = Node(5)
root2.right.right = Node(6)

def identical_trees(root1, root2):
    if root1 is None and root2 is None:
        return True
    if root1 is None or root2 is None:
        return False
    return (root1.data == root2.data and 
            identical_trees(root1.left, root2.left) and 
            identical_trees(root1.right, root2.right))
print("Are the two trees identical:", identical_trees(root, root1))
print("Are the two trees identical:", identical_trees(root, root2))
print("Level order traversal of the tree :")
queue = []
queue.append(root)
while queue:
    current = queue.pop(0)
    print(current.data, end=" ")
    if current.left:
        queue.append(current.left)
    if current.right:
        queue.append(current.right)

def level_by_level(root):
    if root is None:
        return
    queue = [root]
    while queue:
        level_size = len(queue)
        for i in range(level_size):
            current = queue.pop(0)
            print(current.data, end=" ")
            if current.left:
                queue.append(current.left)
            if current.right:
                queue.append(current.right)
        print()
print("\nLevel by level traversal of the tree:")
level_by_level(root)
# def mirror_tree(root):de
#     if root is None:
#         return None
#     root.left, root.right = root.right, root.left
#     mirror_tree(root.left)
#     mirror_tree(root.right)
#     return root

# print("Mirroring the tree:")
# mirror_tree(root)
# print("Inorder traversal after mirroring:")
# inorder(root)
#zig zag order
def zigzag_traversal(root):
    if root is None:
        return
    current_level = [root]
    left_to_right = True
    while current_level:
        level_values = []
        next_level = []
        for node in current_level:
            level_values.append(node.data)
            if node.left:
                next_level.append(node.left)
            if node.right:
                next_level.append(node.right)
        if left_to_right:
            print(' '.join(map(str, level_values)), end=" ")
        else:
            print(' '.join(map(str, level_values[::-1])), end=" ")
        current_level = next_level
        left_to_right = not left_to_right
    print()

print("Zigzag traversal of the tree:")
zigzag_traversal(root)
#leftviev
def legt_view(root):
    if not root:
        return
    queue = [root]
    while queue:
        level_size = len(queue)
        for i in range(level_size):
            node = queue.pop(0)
            if i == 0:
                print(node.data, end=" ")
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    print()
print("Left view of the tree:")
legt_view(root)
#FIND LEVEL OF A NODE
def find_level(root, key, level=0):
    if root is None:
        return -1
    if root.data == key:
        return level
    left_level = find_level(root.left, key, level + 1)
    if left_level != -1:
        return left_level
    return find_level(root.right, key, level + 1)   
key = 5
level = find_level(root, key)
if level != -1:
    print(f"Level of node {key} is: {level}")
else:
    print(f"Node {key} not found in the tree.")