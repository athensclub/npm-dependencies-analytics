"""
Analyze VSCode clustering coefficients to find actual average
"""

import networkx as nx
import xml.etree.ElementTree as ET
import numpy as np

def load_gexf_graph(filepath):
    tree = ET.parse(filepath)
    root = tree.getroot()
    namespace = ''
    if '}' in root.tag:
        namespace = root.tag.split('}')[0].strip('{')
    ns = {'ns': namespace} if namespace else {}
    G = nx.DiGraph()
    for node in root.findall('.//ns:node' if ns else './/node', ns):
        node_id = node.get('id')
        label = node.get('label', node_id)
        G.add_node(node_id, label=label)
    for edge in root.findall('.//ns:edge' if ns else './/edge', ns):
        source = edge.get('source')
        target = edge.get('target')
        if source and target:
            G.add_edge(source, target)
    return G

print("Loading VSCode graph...")
vscode_graph = load_gexf_graph('NPM_Dependency_Analysis/vscode.gexf')

G_und = vscode_graph.to_undirected()
clustering = nx.clustering(G_und)

# Filter to nodes with meaningful neighbors
all_values = list(clustering.values())
valid_nodes = {n: c for n, c in clustering.items() if vscode_graph.degree(n) >= 3}
valid_values = list(valid_nodes.values())

print(f"\n=== VSCode Clustering Coefficient Statistics ===")
print(f"Total nodes: {len(clustering)}")
print(f"Nodes with degree >= 3: {len(valid_nodes)}")
print(f"\nAll nodes:")
print(f"  Mean: {np.mean(all_values):.4f}")
print(f"  Median: {np.median(all_values):.4f}")
print(f"  Min: {np.min(all_values):.4f}")
print(f"  Max: {np.max(all_values):.4f}")
print(f"  Std Dev: {np.std(all_values):.4f}")

print(f"\nNodes with degree >= 3:")
print(f"  Mean: {np.mean(valid_values):.4f}")
print(f"  Median: {np.median(valid_values):.4f}")
print(f"  Min: {np.min(valid_values):.4f}")
print(f"  Max: {np.max(valid_values):.4f}")
print(f"  Std Dev: {np.std(valid_values):.4f}")

print(f"\nPercentiles (nodes with degree >= 3):")
for p in [10, 25, 33, 40, 50, 60, 67, 75, 90]:
    print(f"  {p}th percentile: {np.percentile(valid_values, p):.4f}")

# Find nodes with clustering coefficient around the mean
mean_cc = np.mean(valid_values)
median_cc = np.median(valid_values)

print(f"\n=== Looking for 'Average' clustering nodes ===")
print(f"Using mean: {mean_cc:.4f}")
print(f"Using median: {median_cc:.4f}")

# Find nodes within 10% of mean
tolerance = 0.1
near_mean = [(n, c) for n, c in valid_nodes.items() 
             if abs(c - mean_cc) <= tolerance]

print(f"\nNodes with CC within ±{tolerance} of mean ({mean_cc:.4f}):")
print(f"  Found: {len(near_mean)} nodes")
if near_mean:
    near_mean.sort(key=lambda x: abs(x[1] - mean_cc))
    print("\n  Top 10 closest to mean:")
    for i, (n, c) in enumerate(near_mean[:10], 1):
        label = vscode_graph.nodes[n].get('label', n)
        deg = vscode_graph.degree(n)
        print(f"    {i}. {label[:50]} - CC={c:.4f}, deg={deg}")

# Also check for nodes in the middle range (40th-60th percentile)
p40 = np.percentile(valid_values, 40)
p60 = np.percentile(valid_values, 60)
middle_range = [(n, c) for n, c in valid_nodes.items() 
                if p40 <= c <= p60]

print(f"\nNodes in middle range (40th-60th percentile: {p40:.4f} - {p60:.4f}):")
print(f"  Found: {len(middle_range)} nodes")
if middle_range:
    middle_range.sort(key=lambda x: x[1])
    print("\n  Sample nodes:")
    for i, (n, c) in enumerate(middle_range[:10], 1):
        label = vscode_graph.nodes[n].get('label', n)
        deg = vscode_graph.degree(n)
        print(f"    {i}. {label[:50]} - CC={c:.4f}, deg={deg}")
