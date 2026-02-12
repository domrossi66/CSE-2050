from math import floor, ceil, log2 # used for repr()

class BSTNode:
    def __init__(self, key, value, left=None, right=None):
        """Creates a new BSTNode"""
        self.key = key
        self.value = value
        self.left = left
        self.right = right
        # Optional
        #self.weight = weight
        #self.height = height

    def put(self, key, value):
        """Adds key:value pair to BST, or updates value if key already in BST"""
        # Base case - we have found the key
        if key == self.key: self.value = value  # Mapping ADT
        
        # Key is smaller than self.key
        elif key < self.key:
            if self.left is not None: self.left = self.left.put(key, value)
            else: self.left = BSTNode(key,value)

        # Key is bigger then self.key
        elif key > self.key:
            if self.right is not None: self.right = self.right.put(key, value)
            else: self.right = BSTNode(key,value)

        return self # Will modify this after implementing balancing

    def get(self, key):
        """Returns value associated with key."""
        if key == self.key: return self.value

        elif key < self.key: 
            if self.left is not None: self.left = self.left.get(key)

        elif key > self.key:
            if self.right is not None: self.right = self.right.get(key)

        raise KeyError(f"{key} is not in Tree")
    

    def __contains__(self, key):
        """Returns True if key is in BST rooted at self"""
        if key == self.key: return True
        
        elif key < self.key:
            return key in self.left if self.left is not None else False

        elif key > self.key:
            return key in self.right if self.right is not None else False # "in" invokes "__contains__"

        

    def __repr__(self):
        """Returns a string reprsentation of the BST"""
        L_strings = []
        self._repr(L_strings, level = 0)
       
        # L_strings is a list of lists, e.g.:
        # [['   ---4 ---   '],                          # tree level 0
        #  [' -2 - ', '  ', ' -6 - '],                  # tree level 1
        #  ['1 ', '  ', '3 ', '  ', '5 ', '  ', '7 ']]  # tree level 2


        L_joined = [''.join(level) for level in L_strings]  # join levels into 1 string each
        return '\n'.join(L_joined)                         # join all levels into 1 big string

    def _repr(self, L_strings, level):
        # add a new substring the first time we reach this level
        if level == len(L_strings):
            L_strings.append([])

            # check if we have previous aunts/uncles w/o children
            # manually add an offset on the left if we do.
            if level >= 1:
                offset = 0
                for item in L_strings[-2]:
                    offset+= len(item)
                L_strings[-1].append(' '*offset)
        
        
        # Fill in left tree
        if self.left: wa, wb = self.left._repr(L_strings, level+1)
        else: wa=wb=0

        # write this key, including left-buffer 
        key_width = max(len(str(self.key)), 3) # use at least 3 character long keys, so we get nic looking trees
        L_strings[level].append(' '*wa + '-'*wb + f"{self.key:^{key_width}}") 

        # insert spaces to all levels below, so newly added items have the correct left-offset
        for l in range(level+1, len(L_strings)): L_strings[l].append(' '*key_width)

        # fill in the right tree
        if self.right: wc, wd = self.right._repr(L_strings, level+1)
        else: wc=wd = 0

        # add right-buffer to this key
        L_strings[level][-1] += '-'*wc +' '*wd
        
        # return width of left and right trees
        return wa+wb+floor(key_width/2), wc+wd+ceil(key_width/2) 
            

if __name__ == '__main__':

    ### Some basic trees ###
    #    5
    #   4
    #  3
    # 2
    #1
    input("Adding [5, 4, 3, 2, 1]: ")
    root = BSTNode(5, '5')
    for i in [4, 3, 2, 1]:
        root.put(i, str(i))
    print(root)
    print()


    # 1
    #  2
    #   3
    #    4
    #     5
    #      6
    #       7
    #        8
    #         9
    input("Adding [1, 2, 3, 4, 5, 6, 7, 8, 9]: ")
    root = BSTNode(1, '1')
    for i in range(2, 10):
        root.put(i, str(i))
    print(root)
    print()


    #     4
    #  2       6
    # 1 3   5     7
    #          6.5
    input("Adding [4, 2, 6, 1, 3, 5, 7, 6.5]: ")
    root = BSTNode(4, '4')
    for i in [2, 6, 1, 3, 5, 7, 6.5]:
        assert not i in root
        root.put(i, str(i))
        assert i in root
    print(root)
    print()

    

    input("Adding [e, a, b, c, d, f, g]: ")
    root = BSTNode('e', '4')
    for i in 'abcdfg':
        assert not i in root
        root.put(i, str(i))
        assert i in root
    print(root)
    print()

    # ### Random tree ###
    import random
    newint = random.randint(0, 1000)
    # #print(f"adding {newint}")
    input("Adding random integers: ")
    root = BSTNode(newint, str(newint))
    for i in range(30):
        newint = random.randint(0, 1000)
        #print(f"adding {newint}")
        root.put(newint, str(newint))

    #import pdb; pdb.set_trace()
    print(root)
