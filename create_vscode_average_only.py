"""
Create VSCode AVERAGE clustering coefficient examples only
Using mean CC = 0.1639, showing nodes with CC around 0.1667
"""

import networkx as nx
import matplotlib.pyplot as plt
import xml.etree.ElementTree as ET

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

G = vscode_graph
G_und = G.to_undirected()
clustering = nx.clustering(G_und)

# Get nodes with CC close to mean (0.1639)
mean_cc = 0.1639
valid_nodes = {n: c for n, c in clustering.items() if G.degree(n) >= 3}
near_mean = [(n, c) for n, c in valid_nodes.items() 
             if abs(c - mean_cc) <= 0.05]  # Within 0.05 of mean
near_mean.sort(key=lambda x: abs(x[1] - mean_cc))

print(f"\nCreating visualization for AVERAGE clustering (mean={mean_cc:.4f})...")
print(f"Found {len(near_mean)} nodes near the mean")

# Select 3 best examples
examples = near_mean[:3]

fig = plt.figure(figsize=(18, 6))

for idx, (center_node, clust_coef) in enumerate(examples, 1):
    ax = plt.subplot(1, 3, idx)
    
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
    
    # Draw nodes - YELLOW for average
    node_colors = ['gold' if n == center_node else 'skyblue' 
                  for n in ego_graph.nodes()]
    node_sizes = [400 if n == center_node else 250 
                 for n in ego_graph.nodes()]
    
    nx.draw_networkx_nodes(ego_graph, pos, ax=ax,
                          node_color=node_colors,
                          node_size=node_sizes,
                          edgecolors='black',
                          linewidths=2)
    
    # Labels
    labels = {n: G.nodes[n].get('label', n) for n in ego_graph.nodes()}
    nx.draw_networkx_labels(ego_graph, pos, labels, ax=ax,
                           font_size=9, font_weight='bold')
    
    # Title
    center_label = G.nodes[center_node].get('label', center_node)
    ax.set_title(f'VSCode: {center_label}\nCC={clust_coef:.4f}, deg={ego_graph.degree(center_node)}',
                fontsize=11, fontweight='bold')
    ax.axis('off')
    
    print(f"  {idx}. {center_label} - CC={clust_coef:.4f}, deg={ego_graph.degree(center_node)}")

plt.suptitle(f'VSCode - Average Clustering Coefficient Examples (mean={mean_cc:.4f})', 
            fontsize=14, fontweight='bold', y=1.00)
plt.tight_layout()
plt.savefig('NPM_Dependency_Analysis/presentation_figures/07_vscode_average_clustering.png', 
            dpi=300, bbox_inches='tight')
print("\n✓ Saved: 07_vscode_average_clustering.png")
plt.close()

print(f"\n✓ Done! Created 3 examples with average CC around {mean_cc:.4f}")
