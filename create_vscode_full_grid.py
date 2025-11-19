"""
Create VSCode clustering examples - ALL categories (low, avg, high) - SAME AS ATOM
"""

import networkx as nx
import matplotlib.pyplot as plt
import xml.etree.ElementTree as ET
import numpy as np
import warnings
warnings.filterwarnings('ignore')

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
    for edge in root.findall('.//ns:edge' if ns else './/node', ns):
        source = edge.get('source')
        target = edge.get('target')
        if source and target:
            G.add_edge(source, target)
    return G

print("Loading VSCode graph...")
vscode_graph = load_gexf_graph('NPM_Dependency_Analysis/vscode.gexf')

print("\nCreating VSCode clustering coefficient examples (3x3 grid)...")
fig = plt.figure(figsize=(18, 18))

G = vscode_graph
G_und = G.to_undirected()
clustering = nx.clustering(G_und)

# Filter nodes with enough neighbors
valid_nodes = {n: c for n, c in clustering.items() if G.degree(n) >= 3}
values = list(valid_nodes.values())

# Get 3 categories
categories = [
    ('Low', np.percentile(values, 15), 'low'),
    ('Average', (np.percentile(values, 40), np.percentile(values, 60)), 'avg'),
    ('High', np.percentile(values, 85), 'high')
]

subplot_idx = 1
for cat_name, threshold, cat_type in categories:
    # Select nodes for this category
    if cat_type == 'low':
        candidates = [(n, c) for n, c in valid_nodes.items() if c <= threshold and c > 0]
    elif cat_type == 'avg':
        candidates = [(n, c) for n, c in valid_nodes.items() 
                     if threshold[0] <= c <= threshold[1]]
    else:  # high
        candidates = [(n, c) for n, c in valid_nodes.items() if c >= threshold]
    
    # Sort and get top 3
    candidates.sort(key=lambda x: x[1], reverse=(cat_type == 'high'))
    selected = candidates[:3]
    
    print(f"\n{cat_name} CC:")
    for center_node, clust_coef in selected:
        ax = plt.subplot(3, 3, subplot_idx)
        
        # Get ego network
        neighbors = list(G.neighbors(center_node)) + list(G.predecessors(center_node))
        ego_nodes = set([center_node] + neighbors)
        ego_graph = G.subgraph(ego_nodes)
        
        # Layout
        pos = nx.spring_layout(ego_graph, k=1.5, iterations=50, seed=42)
        
        # Draw edges
        nx.draw_networkx_edges(ego_graph, pos, ax=ax,
                              edge_color='lightgray',
                              arrows=True,
                              arrowsize=10,
                              width=1.0,
                              alpha=0.5)
        
        # Draw nodes
        node_colors = ['red' if n == center_node else 'skyblue' 
                      for n in ego_graph.nodes()]
        node_sizes = [400 if n == center_node else 250 
                     for n in ego_graph.nodes()]
        
        nx.draw_networkx_nodes(ego_graph, pos, ax=ax,
                              node_color=node_colors,
                              node_size=node_sizes,
                              edgecolors='black',
                              linewidths=2)
        
        # Labels - FULL PACKAGE NAMES
        labels = {n: G.nodes[n].get('label', n) for n in ego_graph.nodes()}
        nx.draw_networkx_labels(ego_graph, pos, labels, ax=ax,
                               font_size=9, font_weight='bold')
        
        # Title
        center_label = G.nodes[center_node].get('label', center_node)
        ax.set_title(f'VSCode: {center_label}\nCC={clust_coef:.3f}, deg={ego_graph.degree(center_node)}',
                    fontsize=11, fontweight='bold')
        ax.axis('off')
        
        print(f"  {subplot_idx}: {center_label} (CC={clust_coef:.3f})")
        subplot_idx += 1

plt.suptitle('VSCode - Clustering Coefficient Examples: Low, Average, High', 
            fontsize=14, fontweight='bold', y=0.995)
plt.tight_layout()
plt.savefig('NPM_Dependency_Analysis/presentation_figures/07_vscode_clustering_examples.png', 
            dpi=300, bbox_inches='tight')
print("\n✓ Saved: 07_vscode_clustering_examples.png")
plt.close()

print("✓ Done! Created 3x3 grid with low/average/high clustering examples.")
