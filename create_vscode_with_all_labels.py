"""
Create clustering examples with GUARANTEED labels on ALL nodes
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

def plot_ego_network_with_all_labels(G, center_node, clust_coef, ax, title_prefix):
    """Plot with EVERY node labeled - no exceptions"""
    neighbors = list(G.neighbors(center_node)) + list(G.predecessors(center_node))
    ego_nodes = set([center_node] + neighbors)
    ego_graph = G.subgraph(ego_nodes)
    
    # Wide spacing
    pos = nx.spring_layout(ego_graph, k=4.0, iterations=150, seed=42)
    
    # Minimal edges
    nx.draw_networkx_edges(ego_graph, pos, ax=ax,
                          edge_color='#CCCCCC',
                          arrows=False,
                          width=0.5,
                          alpha=0.3)
    
    # Small nodes to make space for labels
    if clust_coef < 0.3:
        center_color = '#FF6B6B'
    elif clust_coef < 0.6:
        center_color = '#FFD93D'
    else:
        center_color = '#6BCF7F'
    
    for node in ego_graph.nodes():
        x, y = pos[node]
        
        # Draw tiny node
        if node == center_node:
            node_color = center_color
            node_size = 200
        else:
            node_color = '#A0D2EB'
            node_size = 100
            
        circle = plt.Circle((x, y), node_size/10000, color=node_color, 
                           ec='black', linewidth=1, zorder=2, alpha=0.6)
        ax.add_patch(circle)
    
    # NOW DRAW ALL LABELS - one by one, explicitly
    node_list = list(ego_graph.nodes())
    print(f"  Drawing {len(node_list)} labels...")
    
    for idx, node in enumerate(node_list):
        x, y = pos[node]
        label_text = G.nodes[node].get('label', node).split('@')[0][:18]
        
        if node == center_node:
            ax.text(x, y, label_text,
                   fontsize=12,
                   fontweight='bold',
                   ha='center', va='center',
                   bbox=dict(boxstyle='round,pad=0.6',
                            facecolor='yellow',
                            edgecolor='black',
                            linewidth=2.5),
                   zorder=1000)
        else:
            ax.text(x, y, label_text,
                   fontsize=10,
                   ha='center', va='center',
                   bbox=dict(boxstyle='round,pad=0.5',
                            facecolor='white',
                            edgecolor='black',
                            linewidth=1.5),
                   zorder=999)
    
    center_label = G.nodes[center_node].get('label', center_node).split('@')[0]
    ax.set_title(f'{title_prefix}\n{center_label}\nCC={clust_coef:.3f}, deg={ego_graph.degree(center_node)}',
                fontsize=11, fontweight='bold', pad=15)
    ax.axis('off')
    
    # Set proper margins
    ax.margins(0.2)

print("Loading VSCode graph...")
vscode_graph = load_gexf_graph('NPM_Dependency_Analysis/vscode.gexf')
print(f"Loaded {vscode_graph.number_of_nodes()} nodes")

print("\nCreating VSCode clustering examples...")
fig = plt.figure(figsize=(22, 14))
fig.suptitle('VSCode - Clustering Coefficient Examples: Low, Average, High', 
            fontsize=18, fontweight='bold', y=0.98)

categories = ['low', 'average', 'high']
category_names = ['Low CC (<0.3)', 'Average CC (0.3-0.6)', 'High CC (>0.6)']

for row_idx, (category, cat_name) in enumerate(zip(categories, category_names)):
    nodes = get_nodes_by_clustering(vscode_graph, category)
    print(f"\n{cat_name}:")
    
    for col_idx, (node, cc) in enumerate(nodes[:3]):
        print(f"  Subplot {row_idx*3 + col_idx + 1}: {vscode_graph.nodes[node].get('label', node)}")
        ax = plt.subplot(3, 3, row_idx * 3 + col_idx + 1)
        plot_ego_network_with_all_labels(vscode_graph, node, cc, ax, f'VSCode - {cat_name}')

plt.tight_layout()
output_path = 'NPM_Dependency_Analysis/presentation_figures/07_vscode_clustering_examples.png'
plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
print(f"\n✓ Saved: {output_path}")
plt.close()

print("\n✓ Complete! Every single node now has a visible label.")
