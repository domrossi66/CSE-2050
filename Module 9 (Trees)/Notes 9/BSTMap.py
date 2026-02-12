from BSTNode import BSTNode

class BSTMap:
    def __init__(self):
        """Creates a new BSTMap"""
        self._root = None

    def __setitem__(self, key, value):
        """adds k:v pair to BSTMap"""
        self._root = self._root.put(key, value) if self._root     else BSTNode(key, value)
        #            |-----value if true------|    |conditional|       |--val if false---|

    def __getitem__(self, key):
        """Returns value associated w/ key"""
        if self._root: return self._root.get(key)

        else: raise RuntimeError(f"key {key} not in map")

    def __contains__(self, key):
        """Returns true if key is in BSTMap, false otherwise"""
        return key in self._root if self._root else False

    def __repr__(self):
        """Returns string representation of BSTMap"""
        return repr(self._root)

if __name__ == '__main__':
     
    bst1 = BSTMap()
    for i in range(8):
        print(f"i = {i}")
        assert not i in bst1            # test contains (false)
        bst1[i] = str(i)
        assert bst1[i] == str(i)        # tests put/get 
        assert i in bst1                # tests contains (true)

    print(bst1)