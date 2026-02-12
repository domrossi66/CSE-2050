class TreeNode:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right

    def __repr__(self):
        return f"TreeNode({self.data})"

############################################
### Please do not alter the above class. ###
############################################

def height(t):
    """Returns the height of the tree"""
    # Tree is empty
    if t is None:
        return -1
    
    # Find height of left and right subtrees
    else:
        height_left = height(t.left)
        height_right = height(t.right)

    # Return the deeper of the subtrees + the root
    return max(height_left,height_right) + 1
    
def size(t):
    """Returns the number of nodes in the tree"""
    # Tree is empty
    if t is None:
        return 0
    
    # Find the nodes in the left and right subtrees
    else:
        size_left = size(t.left)
        size_right = size(t.right)

    # Return nodes in left + nodes in right + root
    return size_left + size_right + 1

def find_min(t):
    """Finds the minimum element of a node in the tree"""
    # Tree is empty
    if t is None:
        return float("inf")
    
    # Find the min value by searching left and right side
    min_left = find_min(t.left)
    min_right = find_min(t.right)
    
    # Sees whether the min was on the left right or root
    return min(min_left, min_right, t.data)

def find_max(t):
    """Finds the maximum element of a node in the tree"""
    # Tree is empty
    if t is None:
        return float("-inf")
    
    # Find the max value by searching the left and right side
    max_left = find_max(t.left)
    max_right = find_max(t.right)

    # Sees whether the max was on the left right or root
    return max(max_left, max_right, t.data)

def contains(t, k):
    """Sees if a node in the tree contains the element k"""
    # We did not find k
    if t is None:
        return False
    
    # Tree contains element k
    elif t.data == k:
        return True
    
    # Check if k is in the left or right subtree
    else:
        return contains(t.left, k) or contains(t.right, k)
    

def in_order(t):
    """Returns list of elements from in-order traversal of tree"""
    contents = []
    if t:
        contents.extend(in_order(t.left))   # Appends the elements from the left subtree
        contents.append(t.data)             # Appends the root
        contents.extend(in_order(t.right))  # Appends the elements from the right subtree
    return contents

def pre_order(t):
    """Returns list of elements from pre-order traversal of tree"""
    contents = []
    if t:
        contents.append(t.data)
        contents.extend(in_order(t.left))
        contents.extend(in_order(t.right))
    return contents
        

def post_order(t):
    """Returns list of elements from post-order traversal of tree"""
    contents = []
    if t:
        contents.extend(in_order(t.left))
        contents.extend(in_order(t.right))
        contents.append(t.data)
    