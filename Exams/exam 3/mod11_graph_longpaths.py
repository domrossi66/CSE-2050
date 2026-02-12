"""
Implement a non-directional graph that supports:

init(self, V, E) - constructs a new graph with optional set of vertices V and set of edges E
add_vertex(v) - adds vertex to graph
add_edge(e:tuple) - adds edge e to graph. e is a 2-tuple
vertices() - returns generator over all vertices in graph
neighbors(v) - returns generator over all neighbors of v
long_paths(v) - returns a dictionary of vertex:distance_from_source for all vertices in G
    distance from source (the values in this dictionary) should be integers
    the source is at distance of 0 from itself
    non-connected vertices are at a distance of infinity from the source
    choose a traversal algorithm that tends to go deeper into the graph, rather than exploring neighbors in order of their minimum distance from the source.


Be thoughtful about your data structure choices - aim to optimize the speed of long_paths. You are free to use the deque class from the collections module. Relevant interface:

deque.append(x) - adds x to right side of deque
deque.appendleft(x) - adds x to left side of deque
deque.pop() - pops from right side of deque
deque.popleft() - pops from left side of deque

Examples:
if __name__ == '__main__':
    #  A----B----C     X--Y
    #  |         |
    #  |  E------D
    #  | /
    #  F
    V = {"A", "B", "C", "D", "E", "F"}
    E = {("A", "B"), ("B", "C"), ("C", "D"),
         ("D", "E"), ("E", "F"), ("F", "A")}
    
    G = Graph(V, E)
    G.add_vertex("X")
    G.add_vertex("Y")
    G.add_edge(("X", "Y"))

    distances = G.long_paths("A")
    expected_distances_a = {'A':0, 'B':1, 'C':2, 'D':3,
                            'E':4, 'F':5,
                            'X':float('inf'), 'Y':float('inf')}

    expected_distances_b = {'A':0, 'B':5, 'C':4, 'D':3,
                            'E':2, 'F':1,
                            'X':float('inf'), 'Y':float('inf')}
                            
    if distances['B'] == 1:
        for vertex in G.vertices():
            assert distances[vertex] == expected_distances_a[vertex]
        
        for vertex in expected_distances:
            assert distances[vertex] == expected_distances_a[vertex]

    elif distances['B'] == 5:
        for vertex in G.vertices():
                assert distances[vertex] == expected_distances_a[vertex]
            
            for vertex in expected_distances:
                assert distances[vertex] == expected_distances_a[vertex]
    
    else raise AssertionError("returned distances dictionary is not one of 2 expected values: {distances}")
    
"""

from collections import deque

class Graph:
    def __init__(self, V=None, E=None):
        """Creates a new graph with optional sets V and E (vertices and edges)"""
        self.adjacency_dict = {}
        if V is not None:
            for v in V: self.add_vertex(v)
        
        if E is not None:
            for e in E: self.add_edge(e)

    def add_vertex(self, v):
        """Adds vertex v to graph."""
        self.adjacency_dict.setdefault(v, set()) # adds w/ empty set if not in dict already

    def add_edge(self, e):
        """Adds edge e to graph"""
        u, v = e[0], e[1]
        self.adjacency_dict[u].add(v)
        self.adjacency_dict[v].add(u)

    def vertices(self):
        """Returns generator over all vertices in G"""
        return iter(self.adjacency_dict)
    
    def neighbors(self, v):
        """Returns generator over all neighbors of v"""
        return iter(self.adjacency_dict[v])
    
    def fewest_edges(self, v):
        """Performs a breadth-first search starting at v"""
        to_visit = deque()
        to_visit.append((v, None))
        traversal_tree = dict()
        shortest_paths = {u:float('inf') for u in self.vertices()} # initially guess distance of infinity for everything
        shortest_paths[None] = -1 # just before root

        while to_visit:
            a, b = to_visit.popleft()
            if a not in traversal_tree:
                traversal_tree[a] = b
                shortest_paths[a] = shortest_paths[b]+1

                for nbr in self.neighbors(a):
                    to_visit.append((nbr, a))

        return shortest_paths
    
    def long_paths(self, v):
        """Performs a depth-first search starting at v"""
        to_visit = deque()
        to_visit.append((v, None))
        traversal_tree = dict()
        long_paths = {u:float('inf') for u in self.vertices()} # initially guess distance of infinity for everything
        long_paths[None] = -1 # just before root

        while to_visit:
            a, b = to_visit.pop()
            if a not in traversal_tree:
                traversal_tree[a] = b
                long_paths[a] = long_paths[b]+1

                for nbr in self.neighbors(a):
                    to_visit.append((nbr, a))

        return long_paths

if __name__ == '__main__':
    #  A----B----C     X--Y
    #  |         |
    #  |  E------D
    #  | /
    #  F
    V = {"A", "B", "C", "D", "E", "F"}
    E = {("A", "B"), ("B", "C"), ("C", "D"),
         ("D", "E"), ("E", "F"), ("F", "A")}
    
    G = Graph(V, E)
    G.add_vertex("X")
    G.add_vertex("Y")
    G.add_edge(("X", "Y"))

    distances = G.long_paths("A")
    expected_distances_a = {'A':0, 'B':1, 'C':2, 'D':3,
                            'E':4, 'F':5,
                            'X':float('inf'), 'Y':float('inf')}

    expected_distances_b = {'A':0, 'B':5, 'C':4, 'D':3,
                            'E':2, 'F':1,
                            'X':float('inf'), 'Y':float('inf')}

    # Case 1 - visited B first      
    if distances['B'] == 1:
        for vertex in G.vertices():
            assert distances[vertex] == expected_distances_a[vertex]
        
        for vertex in expected_distances_a:
            assert distances[vertex] == expected_distances_a[vertex]

    # Case 2 - visited B last
    elif distances['B'] == 5:
        for vertex in G.vertices():
                assert distances[vertex] == expected_distances_b[vertex]
            
        for vertex in expected_distances_b:
            assert distances[vertex] == expected_distances_b[vertex]
    
    else: raise AssertionError(f"returned distances dictionary is not one of 2 expected values. Your algorithm returned {distances}")