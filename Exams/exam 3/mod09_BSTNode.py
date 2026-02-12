class BSTNode:
    def __init__(self, key, value, left=None, right=None):
        """Creates a new BSTNode"""
        self.key = key
        self.value = value
        self.left = left
        self.right = right

    def put(self, key, value):
        """Adds key:value pair to BST, or updates value if key already in BST"""
        # base case - we've hit the key
        if key == self.key: self.value = value      

        # key is smaller - go left
        elif key < self.key:
            self.left = self.left.put(key, value) if self.left else BSTNode(key, value)

        # key is bigger - go right
        else:
            self.right = self.right.put(key, value) if self.right else BSTNode(key, value)

        return self        
    

    def get(self, key):
        """Returns value associated with key."""
        if key == self.key: return self.value                       # base case

        elif key < self.key:
            if self.left is not None: return self.left.get(key)     # search left

        else: 
            if self.right is not None: return self.right.get(key)   # search right

        raise KeyError(f"key {key} not in BST")
        

    def __contains__(self, key):
        """Returns True if key is in BST rooted at self"""
        if key == self.key: return True
        elif key < self.key: return key in self.left if self.left is not None else False
        else: return key in self.right if self.right is not None else False

    def preorder(self):
        """Returns key, value pairs using pre-order traversal"""
        yield self.key, self.value
        if self.left: yield from self.left.preorder()
        if self.right: yield from self.right.preorder()

    def postorder(self):
        """Generates key, value pairs using post-order traversal"""
        if self.left: yield from self.left.postorder()
        if self.right: yield from self.right.postorder()
        yield self.key, self.value

    def inorder(self):
        """Generates key, value pairs using in-order traversal"""
        if self.left: yield from self.left.inorder()
        yield self.key, self.value
        if self.right: yield from self.right.inorder()

            
"""
# Put
root = BSTNode(2, "two")
root.put(1, "one")
root.put(3, "three")

# Get
assert root.get(1) == "one"
assert root.get(2) == "two"
assert root.get(3) == "three"

try:
    root.get(0)
except KeyError:
    print("examples worked!")

# Contains
for key in [0, 1.5, 2.5, 4]:
    assert key not in root

for key in [1, 2, 3]:
    assert key in root

# Generators
for key, value in root.preorder():
    print(key, value)

for key, value in root.inorder():
    print(key, value)

for key, value in root.postorder():
    print(key, value)
"""

if __name__ == '__main__':

    # init/put/get/contains examples
    root = BSTNode(2, "two")
    root.put(1, "one")
    root.put(3, "three")

    assert root.get(1) == "one"
    assert root.get(2) == "two"
    assert root.get(3) == "three"

    for key in [0, 1.5, 2.5, 4]:
        assert key not in root

    for key in [1, 2, 3]:
        assert key in root

    try:
        root.get(0)
    except KeyError:
        print("examples worked!")

    # preorder/postorder/inorder
    import random
    random.seed(658)
    n = 7
    L = [random.randint(0, 100) for i in range(n)]
    random.shuffle(L)

    root = BSTNode(L[0], str(L[0]))
    for i in range(1, len(L)):
        root.put(L[i], str(L[i]))
    print(root)
    #  -----36 ----
    #  8 -      --66 ----
    #    19    55     --87
    #                82

    L_preorder = []
    L_postorder = []
    L_inorder = []

    for key, value in root.preorder():
        L_preorder.append((key, value))
    
    for key, value in root.postorder():
        L_postorder.append((key, value))

    for key, value in root.inorder():
        L_inorder.append((key, value))

    L_pre_expected = [(36, '36'), (8, '8'), (19, '19'), (66, '66'), (55, '55'), (87, '87'), (82, '82')]
    L_post_expected = [(19, '19'), (8, '8'), (55, '55'), (82, '82'), (87, '87'), (66, '66'), (36, '36')]
    L_in_expected = [(8, '8'), (19, '19'), (36, '36'), (55, '55'), (66, '66'), (82, '82'), (87, '87')]

    assert L_preorder == L_pre_expected
    assert L_postorder == L_post_expected
    assert L_inorder == L_in_expected
    print("traversal examples worked!")

    # create tree
    root = BSTNode(1, "one")

    # test each generator
    L_pre = [(key, value) for key, value in root.preorder()]
    assert L_pre == [(1, "one")]

    L_post = [(key, value) for key, value in root.postorder()]
    assert L_post == [(1, "one")]

    L_in = [(key, value) for key, value in root.inorder()]
    assert L_in == [(1, "one")]
    
    print("traversal examples worked!")