"""
Fix visualizations:
1. Community cores with better label positioning
2. Split high-clustering into two separate images
"""

import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import xml.etree.ElementTree as ET
from collections import defaultdict
import warnings
warnings.filterwarnings('ignore')

def load_gexf_graph(filepath):
    """Load GEXF file with namespace handling"""
    tree = ET.parse(filepath)
    root = tree.getroot()
    
    # Detect namespace
    namespace = ''
    if '}' in root.tag:
        namespace = root.tag.split('}')[0].strip('{')
    
    ns = {'ns': namespace} if namespace else {}
    
    # Create graph
    G = nx.DiGraph()
    
    # Load nodes
    for node in root.findall('.//ns:node' if ns else './/node', ns):
        node_id = node.get('id')
        label = node.get('label', node_id)
        G.add_node(node_id, label=label)
    
    # Load edges
    for edge in root.findall('.//ns:edge' if ns else './/edge', ns):
        source = edge.get('source')
        target = edge.get('target')
        if source and target:
            G.add_edge(source, target)
    
    return G

def get_label_positions_smart(pos, labels, G, ax):
    """Calculate non-overlapping label positions"""
    import numpy as np
    
    label_pos = {}
    used_positions = []
    
    # Sort by degree (high degree nodes get priority for their preferred position)
    nodes_by_degree = sorted(pos.keys(), key=lambda n: G.degree(n), reverse=True)
    
    for node in nodes_by_degree:
        x, y = pos[node]
        
        # Try positions: right, above, left, below, diagonal
        offsets = [
            (0.08, 0),      # right
            (0, 0.08),      # above
            (-0.08, 0),     # left
            (0, -0.08),     # below
            (0.06, 0.06),   # top-right
            (-0.06, 0.06),  # top-left
            (0.06, -0.06),  # bottom-right
            (-0.06, -0.06), # bottom-left
        ]
        
        best_pos = None
        best_dist = 0
        
        for dx, dy in offsets:
            test_pos = (x + dx, y + dy)
            
            # Check distance to all used positions
            if used_positions:
                min_dist = min(
                    ((test_pos[0] - ux)**2 + (test_pos[1] - uy)**2)**0.5
                    for ux, uy in used_positions
                )
            else:
                min_dist = float('inf')
            
            if min_dist > best_dist:
                best_dist = min_dist
                best_pos = test_pos
        
        label_pos[node] = best_pos
        used_positions.append(best_pos)
    
    return label_pos

print("Loading graphs...")
atom_graph = load_gexf_graph('atom.gexf')
vscode_graph = load_gexf_graph('vscode.gexf')
print(f"Atom: {atom_graph.number_of_nodes()} nodes, {atom_graph.number_of_edges()} edges")
print(f"VSCode: {vscode_graph.number_of_nodes()} nodes, {vscode_graph.number_of_edges()} edges")

print("\nDetecting communities...")
from networkx.algorithms import community
atom_communities = community.greedy_modularity_communities(atom_graph.to_undirected())
vscode_communities = community.greedy_modularity_communities(vscode_graph.to_undirected())

print("\n1. Regenerating Community Core Networks (better label positioning)...")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 8))
fig.suptitle('Community Core Networks\\n(Node size = degree, Color = clustering coefficient)', 
             fontsize=14, fontweight='bold', y=0.98)

for ax, G, communities, title in [
    (ax1, atom_graph, atom_communities, 'Atom - Largest Community Core (Top 15 Nodes)'),
    (ax2, vscode_graph, vscode_communities, 'VSCode - Largest Community Core (Top 15 Nodes)')
]:
    # Get largest community
    largest_comm = max(communities, key=len)
    comm_graph = G.subgraph(largest_comm).copy()
    
    # Get top 15 by degree
    top_nodes = sorted(comm_graph.nodes(), 
                      key=lambda n: comm_graph.degree(n), 
                      reverse=True)[:15]
    subgraph = comm_graph.subgraph(top_nodes)
    
    # Calculate metrics
    clustering = nx.clustering(subgraph.to_undirected())
    degrees = dict(subgraph.degree())
    
    # Layout
    pos = nx.spring_layout(subgraph, k=2.5, iterations=100, seed=42)
    
    # Draw edges
    nx.draw_networkx_edges(subgraph, pos, ax=ax, 
                          edge_color='lightgray', 
                          arrows=True, 
                          arrowsize=12,
                          arrowstyle='->', 
                          width=1.0,
                          connectionstyle='arc3,rad=0.1',
                          alpha=0.6)
    
    # Draw nodes
    node_sizes = [degrees[node] * 100 for node in subgraph.nodes()]
    node_colors = [clustering[node] for node in subgraph.nodes()]
    
    nodes = nx.draw_networkx_nodes(subgraph, pos, ax=ax,
                                   node_size=node_sizes,
                                   node_color=node_colors,
                                   cmap=plt.cm.RdYlBu_r,
                                   vmin=0, vmax=1.0,
                                   edgecolors='black',
                                   linewidths=1.5)
    
    # Smart label positioning
    labels = {node: G.nodes[node].get('label', node) for node in subgraph.nodes()}
    label_pos = get_label_positions_smart(pos, labels, subgraph, ax)
    
    # Draw labels with background
    for node, label in labels.items():
        x, y = label_pos[node]
        ax.text(x, y, label, fontsize=10, fontweight='bold',
               ha='center', va='center',
               bbox=dict(boxstyle='round,pad=0.3', 
                        facecolor='white', 
                        edgecolor='gray',
                        alpha=0.9))
    
    ax.set_title(title, fontsize=12, fontweight='bold', pad=10)
    ax.axis('off')
    
    # Add colorbar
    sm = plt.cm.ScalarMappable(cmap=plt.cm.RdYlBu_r, 
                               norm=plt.Normalize(vmin=0, vmax=1.0))
    sm.set_array([])
    cbar = plt.colorbar(sm, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label('Clustering Coefficient', rotation=270, labelpad=20)

plt.tight_layout()
plt.savefig('presentation_figures/04_community_cores.png', dpi=300, bbox_inches='tight')
print("✓ Saved: 04_community_cores.png")
plt.close()

print("\n2. Splitting High-Clustering Neighborhoods into 2 images...")

# Image 1: 3 Atom neighborhoods
print("  Creating part 1 (3 Atom neighborhoods)...")
fig = plt.figure(figsize=(18, 6))
gs = fig.add_gridspec(1, 3, hspace=0.3, wspace=0.3)

for ax_idx, G, title_prefix in [(0, atom_graph, 'Atom')]:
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
        
        # Labels
        labels = {n: G.nodes[n].get('label', n).split('@')[0] 
                 for n in ego_graph.nodes()}
        nx.draw_networkx_labels(ego_graph, pos, labels, ax=ax,
                               font_size=9, font_weight='bold')
        
        # Title with package name only
        center_label = G.nodes[center_node].get('label', center_node).split('@')[0]
        ax.set_title(f'{title_prefix}: {center_label}\nCC={clust_coef:.3f}, deg={ego_graph.degree(center_node)}',
                    fontsize=11, fontweight='bold')
        ax.axis('off')

plt.suptitle('High-Clustering Neighborhoods (Part 1: Atom)', 
            fontsize=14, fontweight='bold', y=0.98)
plt.tight_layout()
plt.savefig('presentation_figures/05a_high_clustering_atom.png', dpi=300, bbox_inches='tight')
print("✓ Saved: 05a_high_clustering_atom.png")
plt.close()

# Image 2: 3 VSCode neighborhoods  
print("  Creating part 2 (3 VSCode neighborhoods)...")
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
    
    # Labels
    labels = {n: G.nodes[n].get('label', n).split('@')[0] 
             for n in ego_graph.nodes()}
    nx.draw_networkx_labels(ego_graph, pos, labels, ax=ax,
                           font_size=9, font_weight='bold')
    
    # Title with package name only
    center_label = G.nodes[center_node].get('label', center_node).split('@')[0]
    ax.set_title(f'VSCode: {center_label}\nCC={clust_coef:.3f}, deg={ego_graph.degree(center_node)}',
                fontsize=11, fontweight='bold')
    ax.axis('off')

plt.suptitle('High-Clustering Neighborhoods (Part 2: VSCode)', 
            fontsize=14, fontweight='bold', y=0.98)
plt.tight_layout()
plt.savefig('presentation_figures/05b_high_clustering_vscode.png', dpi=300, bbox_inches='tight')
print("✓ Saved: 05b_high_clustering_vscode.png")
plt.close()

print("\n✓ All visualizations fixed successfully!")
print("Output directory: presentation_figures/")
