"""
Implement a binary max-heap. Your heap should support at minimum the following operartions, with the noted running times:
* O(logn): add_item(item, priority)
* O(logn): remove_max() -> returns item with maximum priority
* O(1): __len__() -> returns number of entries in heap

Examples
if __name__ == '__main__':
    import random
    random.seed(658)

    # Randomize list of (item, priority) tuples
    h = Heap()
    n = 100
    L = [(str(i), i) for i in range(n)]
    random.shuffle(L)

    # Construct Heap
    for entry in L:
        h.add_item(item=entry[0], priority=entry[1])
    
    # Test remove_max
    expected_item = n-1
    while h:
        assert h.remove_max() == str(expected_item)
        expected_item -= 1
"""
class Heap:
    def __init__(self):
        """Constructs an empty heap"""
        self._L = []
        
    def __len__(self):
        """Returns number of items in heap."""
        return len(self._L)
    
    def _get_parent_idx(self, idx):
        """Returns index of parent. Returns None for parent of root"""
        return (idx-1)//2 if idx!=0 else None
    
    def _get_left_idx(self, idx):
        """Returns index of left child. Returns None if left child not in heap"""
        i_left = 2*idx + 1
        return i_left if i_left < len(self) else None
    
    def _get_right_idx(self, idx):
        """Returns index of right child. Returns None if right child not in heap"""
        i_right = 2*idx+2
        return i_right if i_right <len(self) else None
    
    def _get_max_child_idx(self, idx):
        """Returns index of maximum child. Returns None if no children."""
        idx_left = self._get_left_idx(idx)
        if idx_left is None: return None

        idx_right = self._get_right_idx(idx)
        if idx_right is None: return idx_left
        
        return idx_left if self._L[idx_left][1]>= self._L[idx_right][1] else idx_right

    def add_item(self, item, priority):
        """Adds new item to heap"""
        self._L.append((item, priority))

        self._upheap(len(self)-1)

    def _upheap(self, idx):
        """Upheaps item at index `idx` until heap-ordered"""
        while True:
            idx_p = self._get_parent_idx(idx)
            
            if idx_p is not None and self._L[idx][1] > self._L[idx_p][1]:
                self._L[idx_p], self._L[idx] = self._L[idx], self._L[idx_p]
                idx = idx_p
                continue
            
            break


    def remove_max(self):
        """Removes and returns maximum item"""
        if len(self) == 0:
            raise RuntimeError("Cannot remove from empty heap")

        # Extract item
        item = self._L[0][0]
        
        # Move last item to front, remove last item
        self._L[0] = self._L[-1]
        self._L.pop()
        
        # downheap till balanced
        self._downheap(0)
        
        # return
        return item

    def _downheap(self, idx):
        """Repeatedly downheaps item at index idx until heap-ordered"""
        while True:
            idx_max_child = self._get_max_child_idx(idx)

            if idx_max_child is not None and self._L[idx_max_child][1] > self._L[idx][1]:
                self._L[idx_max_child], self._L[idx] = self._L[idx], self._L[idx_max_child]
                idx = idx_max_child
                continue

            break

    
if __name__ == '__main__':
    import random
    random.seed(658)
    # Randomize list of (item, priority) tuples
    h = Heap()
    n = 100
    L = [(str(i), i) for i in range(n)]
    random.shuffle(L)

    # Construct Heap
    for entry in L:
        h.add_item(item=entry[0], priority=entry[1])
    
    # Test remove_max
    expected_item = n-1
    while h:
        assert h.remove_max() == str(expected_item)
        expected_item -= 1