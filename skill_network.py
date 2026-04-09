import networkx as nx
from pathlib import Path
import json
import re

class SkillNetwork:
    def __init__(self, skills_dir: str = "skills"):
        self.graph = nx.Graph()
        self.skills_dir = Path(skills_dir)
        self.build_network()
    
    def build_network(self):
        for md_file in self.skills_dir.glob("*.md"):
            name = md_file.stem
            self.graph.add_node(name)
    
    def to_mermaid(self):
        lines = ["graph TD"]
        for a, b in self.graph.edges():
            lines.append(f"    {a} --> {b}")
        return "\n".join(lines)

if __name__ == "__main__":
    net = SkillNetwork()
    print(net.to_mermaid())
