"""
Create clustering coefficient comparison visualizations showing:
- Low clustering coefficient examples
- Average clustering coefficient examples  
- High clustering coefficient examples
For both Atom and VSCode
"""

import networkx as nx
import matplotlib.pyplot as plt
import xml.etree.ElementTree as ET
import numpy as np
import warnings
warnings.filterwarnings('ignore')

def load_gexf_graph(filepath):
    """Load GEXF file with namespace handling"""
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
    """Get nodes with low, average, or high clustering coefficients"""
    G_und = G.to_undirected()
    clustering = nx.clustering(G_und)
    
    # Filter nodes with enough neighbors to have meaningful clustering
    valid_nodes = {n: c for n, c in clustering.items() if G.degree(n) >= 3}
    
    if not valid_nodes:
        return []
    
    values = list(valid_nodes.values())
    
    if category == 'low':
        # Bottom 33% with CC > 0 (to avoid isolated structures)
        threshold = np.percentile(values, 15)
        candidates = [(n, c) for n, c in valid_nodes.items() if c <= threshold and c > 0]
    elif category == 'average':
        # Middle 33%
        low_threshold = np.percentile(values, 40)
        high_threshold = np.percentile(values, 60)
        candidates = [(n, c) for n, c in valid_nodes.items() 
                     if low_threshold <= c <= high_threshold]
    else:  # high
        # Top 33%
        threshold = np.percentile(values, 85)
        candidates = [(n, c) for n, c in valid_nodes.items() if c >= threshold]
    
    # Sort by clustering coefficient
    candidates.sort(key=lambda x: x[1], reverse=(category == 'high'))
    
    return candidates[:3] if candidates else []

def plot_ego_network(G, center_node, clust_coef, ax, title_prefix):
    """Plot ego network for a node"""
    neighbors = list(G.neighbors(center_node)) + list(G.predecessors(center_node))
    ego_nodes = set([center_node] + neighbors)
    ego_graph = G.subgraph(ego_nodes)
    
    # Layout
    pos = nx.spring_layout(ego_graph, k=2.0, iterations=100, seed=42)
    
    # Draw edges first (behind everything)
    nx.draw_networkx_edges(ego_graph, pos, ax=ax,
                          edge_color='lightgray',
                          arrows=True,
                          arrowsize=8,
                          width=0.8,
                          alpha=0.4)
    
    # Color based on clustering level
    if clust_coef < 0.3:
        center_color = 'lightcoral'
    elif clust_coef < 0.6:
        center_color = 'gold'
    else:
        center_color = 'limegreen'
    
    node_colors = [center_color if n == center_node else 'lightblue' 
                  for n in ego_graph.nodes()]
    node_sizes = [450 if n == center_node else 250 
                 for n in ego_graph.nodes()]
    
    # Draw nodes
    nx.draw_networkx_nodes(ego_graph, pos, ax=ax,
                          node_color=node_colors,
                          node_size=node_sizes,
                          edgecolors='black',
                          linewidths=1.5,
                          alpha=0.9)
    
    # Draw labels with prominent background - ALL NODES
    labels = {n: G.nodes[n].get('label', n).split('@')[0][:18] 
             for n in ego_graph.nodes()}
    
    for node, (x, y) in pos.items():
        # Larger font and more prominent background for center node
        if node == center_node:
            fontsize = 9
            pad = 0.35
            linewidth = 2
            edgecolor = 'darkred' if clust_coef < 0.3 else ('darkorange' if clust_coef < 0.6 else 'darkgreen')
        else:
            fontsize = 8
            pad = 0.3
            linewidth = 1
            edgecolor = 'gray'
            
        ax.text(x, y, labels[node], 
               fontsize=fontsize, fontweight='bold',
               ha='center', va='center',
               bbox=dict(boxstyle='round,pad=' + str(pad), 
                        facecolor='white', 
                        edgecolor=edgecolor,
                        linewidth=linewidth,
                        alpha=0.95))
    
    # Title
    center_label = G.nodes[center_node].get('label', center_node).split('@')[0]
    ax.set_title(f'{title_prefix}\n{center_label[:20]}\nCC={clust_coef:.3f}, deg={ego_graph.degree(center_node)}',
                fontsize=9, fontweight='bold')
    ax.axis('off')

print("Loading graphs...")
atom_graph = load_gexf_graph('NPM_Dependency_Analysis/atom.gexf')
vscode_graph = load_gexf_graph('NPM_Dependency_Analysis/vscode.gexf')

print("\nAnalyzing clustering coefficients...")

# Create Atom clustering comparison
print("\n1. Creating Atom clustering coefficient comparison...")
fig = plt.figure(figsize=(20, 12))
fig.suptitle('Atom - Clustering Coefficient Examples: Low, Average, High', 
            fontsize=16, fontweight='bold', y=0.98)

categories = ['low', 'average', 'high']
category_names = ['Low CC (<0.3)', 'Average CC (0.3-0.6)', 'High CC (>0.6)']

for row_idx, (category, cat_name) in enumerate(zip(categories, category_names)):
    nodes = get_nodes_by_clustering(atom_graph, category)
    
    for col_idx, (node, cc) in enumerate(nodes[:3]):
        ax = plt.subplot(3, 3, row_idx * 3 + col_idx + 1)
        plot_ego_network(atom_graph, node, cc, ax, f'Atom - {cat_name}')

plt.tight_layout()
plt.savefig('NPM_Dependency_Analysis/presentation_figures/07_atom_clustering_examples.png', 
            dpi=300, bbox_inches='tight')
print("✓ Saved: 07_atom_clustering_examples.png")
plt.close()

# Create VSCode clustering comparison
print("\n2. Creating VSCode clustering coefficient comparison...")
fig = plt.figure(figsize=(20, 12))
fig.suptitle('VSCode - Clustering Coefficient Examples: Low, Average, High', 
            fontsize=16, fontweight='bold', y=0.98)

for row_idx, (category, cat_name) in enumerate(zip(categories, category_names)):
    nodes = get_nodes_by_clustering(vscode_graph, category)
    
    for col_idx, (node, cc) in enumerate(nodes[:3]):
        ax = plt.subplot(3, 3, row_idx * 3 + col_idx + 1)
        plot_ego_network(vscode_graph, node, cc, ax, f'VSCode - {cat_name}')

plt.tight_layout()
plt.savefig('NPM_Dependency_Analysis/presentation_figures/07_vscode_clustering_examples.png', 
            dpi=300, bbox_inches='tight')
print("✓ Saved: 07_vscode_clustering_examples.png")
plt.close()

print("\n✓ All clustering coefficient examples created!")
print("Files created:")
print("  - 07_atom_clustering_examples.png (3x3 grid: low/avg/high)")
print("  - 07_vscode_clustering_examples.png (3x3 grid: low/avg/high)")
