class TreeNode:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right

    def __repr__(self):
        return f"TreeNode({self.key})"

############################################
### Please do not alter the above class. ###
############################################

def count_failures(pred, t):
    """Counts how many nodes do not meet the requirement of pred"""
    # Empty tree
    if t is None:
        return 0
    
    # Adds a failure if the function is false for that node
    if pred(t.data) is False:
        return 1 + count_failures(pred, t.left) + count_failures(pred, t.right) # Continues moving down tree
    
    # Goes down tree
    else:
        return count_failures(pred, t.left) + count_failures(pred, t.right)

def tree_map(f, t):
    """Applies function f to every node in the tree but does not mutate it"""
    new_data = f(t.data)            # Applies function to data
    new_node = TreeNode(new_data)   # Makes a new node with that data

    # Traverses left and right side making new nodes
    new_node.left = tree_map(f, t.left)
    new_node.right = tree_map(f, t.right)

    return new_node

def tree_apply(f, t):
    """Applys function f to every node in the tree via mutation"""

    t.data = f(t.data)  # Applies the function to the data

    # Traverses left and right side altering the nodes
    tree_apply(f, t.left)
    tree_apply(f, t.right)

# Note that not making/returning new nodes means the tree us altered