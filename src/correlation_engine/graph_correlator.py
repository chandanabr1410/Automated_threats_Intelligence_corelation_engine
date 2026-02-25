"""
Graph-based correlation engine using NetworkX.
Connects indicators and finds relationships.
"""

import networkx as nx


class GraphCorrelator:
    def __init__(self):
        self.graph = nx.Graph()

    def add_indicator(self, indicator: str, meta: dict = None):
        """Add node to graph."""
        self.graph.add_node(indicator, **(meta or {}))

    def connect(self, a: str, b: str, meta: dict = None):
        """Create edge between indicators."""
        self.graph.add_edge(a, b, **(meta or {}))

    def neighbors(self, indicator: str):
        """Return list of related indicators."""
        return list(self.graph.neighbors(indicator))

    def degree(self, indicator: str):
        """Return number of connections to an indicator."""
        return self.graph.degree(indicator)
