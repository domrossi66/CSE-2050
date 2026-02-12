from queue2050 import Queue
from stack2050 import Stack

class Graph:
    def __init__(self):
        """Initilizes common graph"""
        raise NotImplementedError("Use EdgeSetGraph or AdjacnecySetGraph")

    def connected(self, v1, v2):
        """Sees if 2 vertices are connected"""
        visited = set()
        def dfs(v): 
            if v == v2:
                return True 
            visited.add(v)
            for neighbor in self.neighbors(v):
                if neighbor not in visited:
                    if dfs(neighbor):
                        return True
            return False
        return dfs(v1)

    def bfs(self, start):
        """BFS"""
        queue = Queue()
        queue.enqueue(start)
        visited = {start: None}
        while not queue.is_empty():
            vertex = queue.dequeue()
            for neighbor in self.neighbors(vertex):
                if neighbor not in visited:
                    visited[neighbor] = vertex
                    queue.enqueue(neighbor)
        return visited

    def dfs(self, start):
        """BFS"""
        stack = Stack()
        stack.push(start)
        visited = {start: None}
        while not stack.is_empty():
            vertex = stack.pop()
            for neighbor in reversed(list(self.neighbors(vertex))):
                if neighbor not in visited:
                    visited[neighbor] = vertex
                    stack.push(neighbor)
        return visited

    def has_cycle(self):
        """Sees if there's a cycle in the graph"""
        visited = set()
        path = []

        def visit(vertex):
            if vertex in path:
                return True, path[path.index(vertex):] + [vertex]
            if vertex in visited:
                return False, None
            visited.add(vertex)
            path.append(vertex)
            for neighbor in self.neighbors(vertex):
                has_cycle, cycle_path = visit(neighbor)
                if has_cycle:
                    return True, cycle_path
            path.pop()
            return False, None

        for v in self:
            if v not in visited:
                has_cycle, cycle_path = visit(v)
                if has_cycle:
                    cycle_edges = [(cycle_path[i], cycle_path[i + 1]) for i in range(len(cycle_path) - 1)]
                    return True, cycle_edges
        return False, None

    def shortest_path(self, v1, v2):
        """Finds the shortest path between 2 nodes"""
        queue = Queue()
        queue.enqueue((v1, 0, [])) 
        visited = set([v1])

        while not queue.is_empty():
            current, dist, path = queue.dequeue()
            if current == v2:
                return (dist, path)

            for neighbor in self.neighbors(current):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.enqueue((neighbor, dist + 1, path + [(current, neighbor)]))

        return (float("inf"), None)


class AdjacencySetGraph(Graph):
    def __init__(self, vertices=set(), edges=set()):
        """Initializes AdjacencySetGraph"""
        self.adj = {v: set() for v in vertices}
        for u, v in edges:
            self.add_edge(u, v)

    def add_vertex(self, v):
        """Adds a vertex to the graph"""
        if v not in self.adj:
            self.adj[v] = set()

    def add_edge(self, u, v):
        """Adds an edge to the graph"""
        if u not in self.adj:
            self.add_vertex(u)
        if v not in self.adj:
            self.add_vertex(v)
        self.adj[u].add(v)

    def neighbors(self, v):
        """Finds the neighbors of a vertex"""
        return iter(self.adj[v])

    def __iter__(self):
        """Iterates over the graph"""
        return iter(self.adj.keys())

class EdgeSetGraph(Graph):
    def __init__(self, vertices=set(), edges=set()):
        """Initializes the edge set graph"""
        self.vertices = vertices
        self.edges = edges

    def add_vertex(self, v):
        """Adds a vertex to the graph"""
        self.vertices.add(v)

    def add_edge(self, u, v):
        """Adds an edge to the graph"""
        self.add_vertex(u)
        self.add_vertex(v)
        self.edges.add((u, v))

    def neighbors(self, v):
        """Finds the neighbors of a vertex"""
        return (y for x, y in self.edges if x == v)

    def __iter__(self):
        """Iterates a graph"""
        return iter(self.vertices)