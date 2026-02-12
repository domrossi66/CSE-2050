class Graph_ES:

    def __init__(self, V, E):
        """Gives the graph a set of vertices and edges"""
        self.V = set()
        self.E = set()

        if V:
            for v in V:
                self.add_vertex(v)

        if E:
            for e in E:
                self.add_edge(e)

    def __len__(self):
        """Returns the number of vertices"""
        return len(self.V)
    
    def __iter__(self):
        """Iterates over all the vertices"""
        yield from self.V

    def add_vertex(self, v):
        """Adds a vertex to the graph"""
        self.V.add(v)

    def remove_vertex(self, v):
        """Removes a vertex from the graph"""
        if v not in self.V: raise ValueError("Vertex not in graph")
        self.V.remove(v)
        self.E = {(u,w) for (u,w) in self.E if u != v and w != v}

    def add_edge(self, e):
        """Adds an edge to the graph"""
        u,v = e
        if u in self.V and v in self.V:
            self.E.add((u,v))
            self.E.add((v,u))

    def remove_edge(self, e):
        """Do you really need a docstring to knoe what this does?"""
        if e not in self.E: raise ValueError("Vertex not in graph")
        u,v = e
        self.E.discard((u,v))
        self.E.discard((v,u))

    def _neighbors(self, v):
        """Returns iterable of all the neighbors"""
        for e in self.E:
            if e[0] == v: yield e[1]
            elif e[1] == v: yield e[0]

class Graph_AS:

    def __init__(self, V, E):
        """Gives the graph a set of vertices and edges"""
        if V: self.AS = {v: set() for v in V} 
        else: self.AS = {}

        if E:
            for u,v in E:
                if u in self.AS and v in self.AS:
                    self.AS[u].add(v)
                    self.AS[v].add(u)

    def __len__(self):
        """Returns the number of vertices"""
        return len(self.V)
    
    def __iter__(self):
        """Iterates over all the vertices"""
        yield from self.V
           
    def add_vertex(self, v):
        """Adds a vertex to the graph"""
        if v not in self.AS:
            self.AS[v] = set()

    def remove_vertex(self, v):
        """Removes a vertex from the graph"""
        if v not in self.V: raise ValueError("Vertex not in graph")
        for i in list(self.AS[v]):
            self.AS[i].remove(v)
        del self.AS[v]

    def add_edge(self, e):
        """Adds an edge to the graph"""
        u,v = e
        if u not in self.AS or v not in self.AS:
            raise KeyError("Edge not in graph")
        self.AS[u].add(v)
        self.AS[v].add(u)

    def remove_edge(self, e):
        """Removes an edge from the graph"""
        if e not in self.E: raise ValueError("Vertex not in graph")
        u,v = e
        if u in self.AS and v in self.AS and v in self.AS[u]:
            self.AS[u].remove(v)
            self.AS[v].remove(u)

    def _neighbors(self, v):
        """Returns iterable of all the neighbors"""
        for e in self.E:
            if e[0] == v: yield e[1]
            elif e[1] == v: yield e[0]