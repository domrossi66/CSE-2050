class EdgeSet:
    def __init__(self, V= None, E= None):
        """Creates graph of vertices and edges"""
        self.V = set()
        self.E =set()

        if V is not None:
            for v in V:
                self.add_vertex(v)

        if E is not None:
             for e in E:
                 self.add_edge(e)

    def add_vertex(self, v):
        """Adds vertex to our graph"""
        self.V.add(v)

    def add_edge(self, e):
        """Add edge to our graph"""
        self.E.add(e)   # Assumes e is an appropriate tuple

    def is_connected(self, v1, v2):
        """Helper function"""
        return self._is_connected(v1, v2, set())

    def _is_connected(self, v1, v2, visited):
        """Returns True if 2 vertices are connected"""
        if v1 == v2: return True        # Base case: found it
        if v1 in visited: return False  # Already visited: must be False
        visited.add(v1)
        for nbr in self.nbrs(v1):
            if self._is_connected(nbr, v2): return True
        return False

    def nbrs(self, v):
        """Return iterator of all neighbors of v"""
        for e in self.E:
            if e[0] == v: yield e[1]
            elif e[1] == v: yield e[0]
        

    def shortest_path(self, v1, v2):
        """Returns the shortest path from v1 to v2"""


    def find_path_recursive(self, v1, v2):
        """Recursively finds paths between v1 and v2"""
    


if __name__ == '__main__':
    #############################################
    #                                           #
    #                                Portland   #
    #                               / 114 miles #
    #                              /            #
    #               ____________Boston          #
    #     101 miles_/         _/                #
    #            _/          /    85 miles      #
    #           /           |                   #
    #        Hartford------Storrs               #
    #       /           27 mi                   #
    #      / 117 mi                             #
    #     /                                     #
    #   NYC                                     #
    #                                           #
    #   DC                                      #
    #                                           #
    #############################################
    Graph = EdgeSet # Use EdgeSet as our data struture
    V = {'DC', 'NYC', 'Hartford', 'Storrs', 'Boston', 'Portland'} # create a set of vertices
    E = {('NYC', 'Hartford', 177),
         ('Hartford', 'Storrs', 27), ('Hartford', 'Boston', 101),
         ('Storrs', 'Boston', 85),
         ('Boston', 'Portland', 114)} # create a set of edges (ignore weights for now)
    g = EdgeSet(V, E)

    # Test some True's from `NYC`
    for city in ['Hartford', 'Storrs', 'Boston', 'Portland']:
        print(f"Testing g.is_connected('NYC', {city})")
        assert g.is_connected('NYC', city)
        print(f"g.is_connected('NYC', {city}) works!\n")

        print(f"Testing g.is_connected({city}, 'NYC')")
        assert g.is_connected(city, 'NYC')
        print(f"g.is_connected({city}, 'NYC') works!\n")
    
    # Test a False from `NYC`
    print(f"Testing not g.is_connected('NYC', 'DC')")
    assert not g.is_connected('NYC', 'DC')
    print(f"not g.is_connected('NYC', 'DC') works!\n")

    print(f"Testing not g.is_connected('NYC', 'DC')")
    assert not g.is_connected('DC', 'NYC')
    print(f"not g.is_connected('NYC', 'DC') works!\n")