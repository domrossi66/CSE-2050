"""
Implement a *non-directional* graph that supports:
* init(self, V, E) - constructs a new graph with optional set of vertices V and set of edges E
* add_vertex(v) - adds vertex to graph
* add_edge(e:tuple) - adds edge e to graph. e is a 2-tuple
* vertices() - returns generator over all vertices in graph
* neighbors(v) - returns generator over all neighbors of v
* fewest_edges(v) - returns a dictionary of vertex:min_dist_from_source for all vertices in v
    * distnace from source (the values in this dictionary) should be integers
    * the source is a distance of 0 from itself
    * the source is a distance of infinity from any non-connected vertices

Be thoughtful about your data structure choices - aim to to optimize the speed of bfs. You are free to use the deque class from the collections module. Relevant interface:
* deque.append(x) - adds x to right side of deque
* deque.appendleft(x) - adds x to left side of deque
* deque.pop() - pops from right side of deque
* deque.popleft() - pops from left side of deque

Examples:
if __name__ == '__main__':
    #  A----B----C     X--Y
    #  |   /     |
    #  |  E------F
    #  | /
    #  D
    V = {"A", "B", "C", "D", "E", "F"}
    E = {("A", "B"), ("A", "D"),
         ("B", "C"), ("B", "E"),
         ("C", "F"),
         ("D", "E"),
         ("E", "F")}
    
    G = Graph(V, E)
    G.add_vertex("X")
    G.add_vertex("Y")
    G.add_edge(("X", "Y"))

    distances = G.fewest_edges("A")
    expected_distances = {'A':0,
                          'B':1, 'D':1,
                          'C':2, 'E':2,
                          'F':3,
                          'X':float('inf'), 'Y':float('inf')}
    
    for vertex in G.vertices():
        assert distances[vertex] == expected_distances[vertex]
    
    for vertex in expected_distances:
        assert distances[vertex] == expected_distances[vertex]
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



if __name__ == '__main__':
    #  A----B----C     X--Y
    #  |   /     |
    #  |  E------F
    #  | /
    #  D
    V = {"A", "B", "C", "D", "E", "F"}
    E = {("A", "B"), ("A", "D"),
         ("B", "C"), ("B", "E"),
         ("C", "F"),
         ("D", "E"),
         ("E", "F")}
    
    G = Graph(V, E)
    G.add_vertex("X")
    G.add_vertex("Y")
    G.add_edge(("X", "Y"))

    distances = G.fewest_edges("A")
    expected_distances = {'A':0,
                          'B':1, 'D':1,
                          'C':2, 'E':2,
                          'F':3,
                          'X':float('inf'), 'Y':float('inf')}
    
    for vertex in G.vertices():
        assert distances[vertex] == expected_distances[vertex]
    
    for vertex in expected_distances:
        assert distances[vertex] == expected_distances[vertex]