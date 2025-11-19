"""
Create VSCode clustering examples using the EXACT same method as Atom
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
    for edge in root.findall('.//ns:edge' if ns else './/edge', ns):
        source = edge.get('source')
        target = edge.get('target')
        if source and target:
            G.add_edge(source, target)
    return G

def get_nodes_by_clustering(G, category='low'):
    G_und = G.to_undirected()
    clustering = nx.clustering(G_und)
    valid_nodes = {n: c for n, c in clustering.items() if G.degree(n) >= 3}
    if not valid_nodes:
        return []
    values = list(valid_nodes.values())
    if category == 'low':
        threshold = np.percentile(values, 15)
        candidates = [(n, c) for n, c in valid_nodes.items() if c <= threshold and c > 0]
    elif category == 'average':
        low_threshold = np.percentile(values, 40)
        high_threshold = np.percentile(values, 60)
        candidates = [(n, c) for n, c in valid_nodes.items() 
                     if low_threshold <= c <= high_threshold]
    else:
        threshold = np.percentile(values, 85)
        candidates = [(n, c) for n, c in valid_nodes.items() if c >= threshold]
    candidates.sort(key=lambda x: x[1], reverse=(category == 'high'))
    return candidates[:3] if candidates else []

def plot_ego_network(G, center_node, clust_coef, ax, title_prefix):
    """EXACT same function as used for Atom"""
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
    
    # Title with package name
    center_label = G.nodes[center_node].get('label', center_node)
    ax.set_title(f'{title_prefix}: {center_label}\nCC={clust_coef:.3f}, deg={ego_graph.degree(center_node)}',
                fontsize=11, fontweight='bold')
    ax.axis('off')

print("Loading VSCode graph...")
vscode_graph = load_gexf_graph('NPM_Dependency_Analysis/vscode.gexf')

print("\nCreating VSCode clustering examples (SAME AS ATOM)...")
fig = plt.figure(figsize=(18, 6))
gs = fig.add_gridspec(1, 3, hspace=0.3, wspace=0.3)

G = vscode_graph
G_und = G.to_undirected()
clustering = nx.clustering(G_und)

# Get top 3 high-clustering nodes
high_clust_nodes = sorted(clustering.items(), 
                         key=lambda x: x[1], 
                         reverse=True)[:3]

for idx, (center_node, clust_coef) in enumerate(high_clust_nodes):
    ax = fig.add_subplot(gs[0, idx])
    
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
    
    # Labels - KEEP FULL PACKAGE NAMES
    labels = {n: G.nodes[n].get('label', n) for n in ego_graph.nodes()}
    nx.draw_networkx_labels(ego_graph, pos, labels, ax=ax,
                           font_size=9, font_weight='bold')
    
    # Title with package name
    center_label = G.nodes[center_node].get('label', center_node)
    ax.set_title(f'VSCode: {center_label}\nCC={clust_coef:.3f}, deg={ego_graph.degree(center_node)}',
                fontsize=11, fontweight='bold')
    ax.axis('off')

plt.suptitle('High-Clustering Neighborhoods (Part 2: VSCode)', 
            fontsize=14, fontweight='bold', y=0.98)
plt.tight_layout()
plt.savefig('NPM_Dependency_Analysis/presentation_figures/05b_high_clustering_vscode.png', dpi=300, bbox_inches='tight')
print("✓ Saved: 05b_high_clustering_vscode.png")
plt.close()

print("✓ Done! Used exact same method as Atom.")
