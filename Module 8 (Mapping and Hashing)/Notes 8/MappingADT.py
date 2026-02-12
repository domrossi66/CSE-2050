class Entry:
    def __init__(self, key, value):
        "Initializes a new entry w/ key and value"
        self.key = key
        self.value = value

    def __repr__(self):
        "String representation of entry"
        return f"Entry(key={self.key}, value={self.value})"
    
class Mapping:
    """Implements the Mapping ADT"""

    def __init__(self):
        """"""
        self._L = []    # List of entries

    def __setitem__(self, key, value):
        """"""
        new_entry = Entry(key, value)   # New entry
        
        for entry in self._L:   # Find entries we currently have
            if key == entry.key:    # If the key alr exists
                entry.value = value # Updates that key's value

        self._L.append(new_entry)   # Adds a new entry if the key does not exist


    def __getitem__(self, key):
        """"""
        # Searches the entries to find a value to return
        for entry in self._L:
            if entry.key == key:
                return entry.value
            
        # Raises a key error if it doesn't exist
        raise KeyError(f"Key {key} not in Mapping")
    
    def __len__(self):
        """"""
        return len(self._L)
    
    def pop(self, key):
        """"""
        for idx, entry in enumerate(self._L):
            if entry.key == key:
                self._L.pop(idx)
                return self.value
        raise KeyError


#########################################
# Init and create a few key:value pairs #
#########################################
my_map = Mapping()
my_map['jake'] = {'CSE 2050', 'CSE 4940', 'ENGR 1166'}  # __setitem__
my_map['lina'] = {'CSE 2050', 'CSE 3500'}
print(my_map['jake'])                                   # __getitem__
print(my_map['lina'])

assert my_map['jake'] == {'CSE 2050', 'CSE 4940', 'ENGR 1166'}
assert my_map['lina'] == {'CSE 2050', 'CSE 3500'}
##########################################################
#           keys : values                                #
# my_map: {'jake': {'CSE 2050', 'CSE4940', 'ENGR 1166'}, #
#          'lina': {'CSE 2050', 'CSE 3500'},             #
#         }                                              #
##########################################################


############################################################################
# Test that we can *add* to a value or *replace* that value, as apropriate #
############################################################################
my_map['jake'].add('CSE 3666')
my_map['lina'] = 'hello'      
print(my_map['jake'])
print(my_map['lina'])

assert my_map['jake'] == {'CSE 2050', 'CSE 4940', 'ENGR 1166', 'CSE 3100'}
assert my_map['lina'] == 'hello'
######################################################################
#           keys : values                                            #
# my_map: {'jake': {'CSE 2050', 'CSE4940', 'ENGR 1166', 'CSE 3100'}, #
#          'lina': 'hello',                                          #
#         }                                                          #
######################################################################