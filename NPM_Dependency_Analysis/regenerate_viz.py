"""
Regenerate presentation visualizations with layout improvements
"""

import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import os
import numpy as np
import xml.etree.ElementTree as ET

def load_gexf_graph(file_path):
    """Load a GEXF graph file using custom XML parsing."""
    if not os.path.exists(file_path):
        print(f"File {file_path} not found.")
        return None
    
    tree = ET.parse(file_path)
    root = tree.getroot()
    
    # Try different GEXF namespace versions
    namespaces = [
        '{http://gexf.net/1.3}',
        '{http://gexf.net/1.2}',
        '{http://www.gexf.net/1.2draft}',
        ''
    ]
    
    # Find graph element with any namespace
    graph = None
    ns = ''
    for namespace in namespaces:
        graph = root.find(f'{namespace}graph')
        if graph is not None:
            ns = namespace
            break
    
    if graph is None:
        graph = root.find('.//graph')
    
    if graph is None:
        print("No graph element found")
        return None
    
    # Create NetworkX graph
    is_directed = graph.get('defaultedgetype', 'directed') == 'directed'
    G = nx.DiGraph() if is_directed else nx.Graph()
    
    # Parse nodes
    nodes = graph.find(f'{ns}nodes') if ns else graph.find('nodes')
    if nodes is None:
        nodes = root.find('.//{http://gexf.net/1.3}nodes') or root.find('.//nodes')
    
    if nodes is not None:
        for node in nodes.findall(f'{ns}node') if ns else nodes.findall('node'):
            node_id = node.get('id')
            label = node.get('label', node_id)
            G.add_node(node_id, label=label)
    
    # Parse edges
    edges = graph.find(f'{ns}edges') if ns else graph.find('edges')
    if edges is None:
        edges = root.find('.//{http://gexf.net/1.3}edges') or root.find('.//edges')
    
    if edges is not None:
        for edge in edges.findall(f'{ns}edge') if ns else edges.findall('edge'):
            source = edge.get('source')
            target = edge.get('target')
            if source and target:
                G.add_edge(source, target)
    
    return G

print("Loading graphs...")
atom_graph = load_gexf_graph('atom.gexf')
vscode_graph = load_gexf_graph('vscode.gexf')

if not atom_graph or not vscode_graph:
    print("Error loading graphs!")
    exit(1)

print(f"Atom: {atom_graph.number_of_nodes()} nodes, {atom_graph.number_of_edges()} edges")
print(f"VSCode: {vscode_graph.number_of_nodes()} nodes, {vscode_graph.number_of_edges()} edges")

# Create output directory
output_dir = 'presentation_figures'
os.makedirs(output_dir, exist_ok=True)

# Get community data (greedy modularity)
print("\nDetecting communities...")
atom_greedy_communities = list(nx.community.greedy_modularity_communities(atom_graph.to_undirected()))
vscode_greedy_communities = list(nx.community.greedy_modularity_communities(vscode_graph.to_undirected()))

# Get core nodes from largest communities
sorted_atom_greedy = sorted(atom_greedy_communities, key=len, reverse=True)
sorted_vscode_greedy = sorted(vscode_greedy_communities, key=len, reverse=True)

# Get top nodes by degree centrality
atom_degree_cent = nx.degree_centrality(atom_graph)
vscode_degree_cent = nx.degree_centrality(vscode_graph)

atom_comm_subgraph = atom_graph.subgraph(sorted_atom_greedy[0])
vscode_comm_subgraph = vscode_graph.subgraph(sorted_vscode_greedy[0])

core_nodes_atom = sorted([(n, atom_degree_cent[n]) for n in sorted_atom_greedy[0]], 
                         key=lambda x: x[1], reverse=True)
core_nodes_vscode = sorted([(n, vscode_degree_cent[n]) for n in sorted_vscode_greedy[0]], 
                           key=lambda x: x[1], reverse=True)

core_atom_nodes = [n for n, _ in core_nodes_atom[:15]]
core_vscode_nodes = [n for n, _ in core_nodes_vscode[:15]]

atom_core_subgraph = atom_comm_subgraph.subgraph(core_atom_nodes)
vscode_core_subgraph = vscode_comm_subgraph.subgraph(core_vscode_nodes)

# 1. Regenerate Community Core Networks with LARGER text and nodes
print("\n1. Regenerating Community Core Networks (larger fonts)...")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 10))

# ATOM
pos_atom = nx.spring_layout(atom_core_subgraph, k=1, iterations=50, seed=42)
atom_node_colors = [nx.clustering(atom_graph, node) for node in atom_core_subgraph.nodes()]
atom_node_sizes = [atom_core_subgraph.degree(node) * 80 for node in atom_core_subgraph.nodes()]  # INCREASED from 50

nx.draw_networkx_edges(atom_core_subgraph, pos_atom, ax=ax1, 
                      edge_color='gray', alpha=0.3, arrows=True, 
                      arrowsize=10, width=0.8, connectionstyle='arc3,rad=0.1')  # INCREASED

nx.draw_networkx_nodes(atom_core_subgraph, pos_atom, ax=ax1,
                      node_color=atom_node_colors, 
                      node_size=atom_node_sizes,
                      cmap='YlOrRd', vmin=0, vmax=1, alpha=0.8)

labels_atom = {}
for node, _ in core_nodes_atom[:8]:
    if node in atom_core_subgraph:
        label = atom_graph.nodes[node].get('label', node)
        labels_atom[node] = label

nx.draw_networkx_labels(atom_core_subgraph, pos_atom, labels_atom, 
                       font_size=9, ax=ax1, font_weight='bold')  # INCREASED from 7

ax1.set_title('Atom - Largest Community Core (Top 15 Nodes)', 
             fontsize=16, fontweight='bold')  # INCREASED
ax1.axis('off')

sm1 = plt.cm.ScalarMappable(cmap='YlOrRd', norm=plt.Normalize(vmin=0, vmax=1))
sm1.set_array([])
cbar1 = plt.colorbar(sm1, ax=ax1, fraction=0.046, pad=0.04)
cbar1.set_label('Clustering Coefficient', rotation=270, labelpad=20, fontsize=12)  # INCREASED

# VSCODE
pos_vscode = nx.spring_layout(vscode_core_subgraph, k=1, iterations=50, seed=42)
vscode_node_colors = [nx.clustering(vscode_graph, node) for node in vscode_core_subgraph.nodes()]
vscode_node_sizes = [vscode_core_subgraph.degree(node) * 80 for node in vscode_core_subgraph.nodes()]  # INCREASED

nx.draw_networkx_edges(vscode_core_subgraph, pos_vscode, ax=ax2,
                      edge_color='gray', alpha=0.3, arrows=True,
                      arrowsize=10, width=0.8, connectionstyle='arc3,rad=0.1')  # INCREASED

nx.draw_networkx_nodes(vscode_core_subgraph, pos_vscode, ax=ax2,
                      node_color=vscode_node_colors,
                      node_size=vscode_node_sizes,
                      cmap='YlGnBu', vmin=0, vmax=1, alpha=0.8)

labels_vscode = {}
for node, _ in core_nodes_vscode[:8]:
    if node in vscode_core_subgraph:
        label = vscode_graph.nodes[node].get('label', node)
        labels_vscode[node] = label

nx.draw_networkx_labels(vscode_core_subgraph, pos_vscode, labels_vscode,
                       font_size=9, ax=ax2, font_weight='bold')  # INCREASED

ax2.set_title('VSCode - Largest Community Core (Top 15 Nodes)',
             fontsize=16, fontweight='bold')  # INCREASED
ax2.axis('off')

sm2 = plt.cm.ScalarMappable(cmap='YlGnBu', norm=plt.Normalize(vmin=0, vmax=1))
sm2.set_array([])
cbar2 = plt.colorbar(sm2, ax=ax2, fraction=0.046, pad=0.04)
cbar2.set_label('Clustering Coefficient', rotation=270, labelpad=20, fontsize=12)  # INCREASED

plt.suptitle('Community Core Networks\\n(Node size = degree, Color = clustering coefficient)',
            fontsize=18, fontweight='bold')  # INCREASED
plt.tight_layout()
plt.savefig(os.path.join(output_dir, '04_community_cores.png'), dpi=300, bbox_inches='tight')
print("   Saved: 04_community_cores.png")
plt.close()

# 2. Regenerate High-Clustering Neighborhoods with SHORTER TITLES
print("\n2. Regenerating High-Clustering Neighborhoods (shorter titles, larger fonts)...")

# Get high-clustering nodes
atom_clustering_dict = nx.clustering(atom_graph)
vscode_clustering_dict = nx.clustering(vscode_graph)

high_clustering_atom = [(n, c) for n, c in atom_clustering_dict.items() 
                       if c > 0 and atom_graph.degree(n) >= 3]
high_clustering_atom.sort(key=lambda x: x[1], reverse=True)

high_clustering_vscode = [(n, c) for n, c in vscode_clustering_dict.items() 
                          if c > 0 and vscode_graph.degree(n) >= 3]
high_clustering_vscode.sort(key=lambda x: x[1], reverse=True)

def analyze_node_neighborhood(graph, node, depth=1):
    successors = set(graph.successors(node))
    predecessors = set(graph.predecessors(node))
    neighbors = successors | predecessors
    
    if len(neighbors) == 0:
        return None
    
    subgraph_nodes = neighbors | {node}
    subgraph = graph.subgraph(subgraph_nodes)
    
    return subgraph

atom_interesting_subgraphs = []
for i, (node, clust) in enumerate(high_clustering_atom[:3], 1):
    subgraph = analyze_node_neighborhood(atom_graph, node)
    if subgraph:
        atom_interesting_subgraphs.append((node, subgraph, clust))

vscode_interesting_subgraphs = []
for i, (node, clust) in enumerate(high_clustering_vscode[:3], 1):
    subgraph = analyze_node_neighborhood(vscode_graph, node)
    if subgraph:
        vscode_interesting_subgraphs.append((node, subgraph, clust))

def plot_subgraph_improved(ax, graph, subgraph, center_node, title, clustering_coef):
    pos = nx.spring_layout(subgraph, k=0.5, iterations=50, seed=42)
    center_label = graph.nodes[center_node].get('label', center_node)
    other_nodes = [n for n in subgraph.nodes() if n != center_node]
    
    nx.draw_networkx_edges(subgraph, pos, ax=ax, edge_color='gray', 
                          alpha=0.4, arrows=True, arrowsize=12,  # INCREASED
                          connectionstyle='arc3,rad=0.1', width=0.8)  # INCREASED
    
    nx.draw_networkx_nodes(subgraph, pos, nodelist=other_nodes, 
                          node_color='lightblue', node_size=300,  # INCREASED from 200
                          ax=ax, alpha=0.7)
    
    nx.draw_networkx_nodes(subgraph, pos, nodelist=[center_node],
                          node_color='red', node_size=600,  # INCREASED from 500
                          ax=ax, alpha=0.9)
    
    labels = {center_node: center_label}
    degrees = dict(subgraph.degree())
    top_neighbors = sorted([(n, d) for n, d in degrees.items() if n != center_node],
                          key=lambda x: x[1], reverse=True)[:4]
    
    for node, _ in top_neighbors:
        label = graph.nodes[node].get('label', node)
        labels[node] = label
    
    nx.draw_networkx_labels(subgraph, pos, labels, font_size=8, ax=ax, font_weight='bold')  # INCREASED
    
    stats_text = f"""Nodes: {subgraph.number_of_nodes()}
Edges: {subgraph.number_of_edges()}
Density: {nx.density(subgraph):.3f}
Clustering: {clustering_coef:.4f}"""
    
    ax.text(0.02, 0.98, stats_text, transform=ax.transAxes,
           fontsize=10, verticalalignment='top',  # INCREASED from 8
           bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    # SHORTER title - extract package name only
    short_title = title.split(': ')
    if len(short_title) > 1:
        pkg_name = short_title[1].split('@')[0] if '@' in short_title[1] else short_title[1][:20]
        title = f"{short_title[0]}: {pkg_name}"
    
    ax.set_title(title, fontsize=12, fontweight='bold')  # INCREASED from 11
    ax.axis('off')

fig = plt.figure(figsize=(20, 12))

for i, (node, subgraph, clust) in enumerate(atom_interesting_subgraphs[:3], 1):
    ax = plt.subplot(2, 3, i)
    label = atom_graph.nodes[node].get('label', node)
    title = f"Atom HC-{i}: {label}"
    plot_subgraph_improved(ax, atom_graph, subgraph, node, title, clust)

for i, (node, subgraph, clust) in enumerate(vscode_interesting_subgraphs[:3], 1):
    ax = plt.subplot(2, 3, 3 + i)
    label = vscode_graph.nodes[node].get('label', node)
    title = f"VSCode HC-{i}: {label}"
    plot_subgraph_improved(ax, vscode_graph, subgraph, node, title, clust)

red_patch = mpatches.Patch(color='red', label='Center Node (High Clustering)')
blue_patch = mpatches.Patch(color='lightblue', label='Neighbor Nodes')
fig.legend(handles=[red_patch, blue_patch], loc='upper center', 
          bbox_to_anchor=(0.5, 0.98), ncol=2, fontsize=12)  # INCREASED

plt.suptitle('High-Clustering Node Neighborhoods', 
            fontsize=18, fontweight='bold', y=0.995)  # INCREASED
plt.tight_layout(rect=[0, 0, 1, 0.97])
plt.savefig(os.path.join(output_dir, '05_high_clustering_neighborhoods.png'), dpi=300, bbox_inches='tight')
print("   Saved: 05_high_clustering_neighborhoods.png")
plt.close()

# 3. Split Circular Dependencies into 2 images (3 cycles + 2 cycles)
print("\n3. Generating Circular Dependencies (split into 2 images)...")

# Find cycles
def find_interesting_cycles(graph, max_cycles=10, max_length=8):
    cycles = []
    try:
        all_cycles = list(nx.simple_cycles(graph))
        filtered_cycles = [c for c in all_cycles if 3 <= len(c) <= max_length]
        filtered_cycles.sort(key=len)
        return filtered_cycles[:max_cycles]
    except:
        return []

vscode_cycles = find_interesting_cycles(vscode_graph, max_cycles=5, max_length=8)
print(f"   Found {len(vscode_cycles)} VSCode cycles")

def visualize_cycle(G, cycle, title, ax):
    cycle_nodes = set(cycle)
    neighbors = set()
    for node in cycle:
        neighbors.update(G.predecessors(node))
        neighbors.update(G.successors(node))
    
    all_nodes = cycle_nodes.union(neighbors)
    subgraph = G.subgraph(all_nodes)
    
    pos = {}
    n_cycle = len(cycle)
    for i, node in enumerate(cycle):
        angle = 2 * np.pi * i / n_cycle
        pos[node] = (np.cos(angle), np.sin(angle))
    
    non_cycle = [n for n in all_nodes if n not in cycle_nodes]
    if non_cycle:
        spring_pos = nx.spring_layout(subgraph, pos=pos, fixed=cycle_nodes, k=2, iterations=50)
        for node in non_cycle:
            pos[node] = spring_pos[node]
    
    cycle_edges = set()
    for i in range(len(cycle)):
        u = cycle[i]
        v = cycle[(i + 1) % len(cycle)]
        if subgraph.has_edge(u, v):
            cycle_edges.add((u, v))
    
    other_edges = [(u, v) for u, v in subgraph.edges() if (u, v) not in cycle_edges]
    
    nx.draw_networkx_edges(subgraph, pos, edgelist=other_edges, 
                          edge_color='gray', alpha=0.3, width=0.5,
                          arrows=True, arrowsize=8, ax=ax)
    
    nx.draw_networkx_edges(subgraph, pos, edgelist=list(cycle_edges),
                          edge_color='red', width=3.0, alpha=0.9,
                          arrows=True, arrowsize=15, ax=ax,
                          connectionstyle='arc3,rad=0.1')
    
    node_colors = ['#ff6b6b' if n in cycle_nodes else '#c8d6e5' for n in subgraph.nodes()]
    node_sizes = [800 if n in cycle_nodes else 300 for n in subgraph.nodes()]
    
    nx.draw_networkx_nodes(subgraph, pos, node_color=node_colors,
                          node_size=node_sizes, alpha=0.9, ax=ax)
    
    labels = {n: G.nodes[n].get('label', n) for n in subgraph.nodes()}
    nx.draw_networkx_labels(subgraph, pos, labels, font_size=6, ax=ax, font_weight='bold')
    
    ax.set_title(title, fontsize=11, fontweight='bold')
    ax.axis('off')
    
    cycle_path = ' → '.join([G.nodes[n].get('label', n) for n in cycle[:3]])
    if len(cycle) > 3:
        cycle_path += ' → ...'
    
    ax.text(0.5, -0.05, cycle_path, transform=ax.transAxes, 
            ha='center', fontsize=6, style='italic', color='red',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.3))

# Part 1: First 3 cycles
fig, axes = plt.subplots(1, 3, figsize=(18, 6))
for idx in range(min(3, len(vscode_cycles))):
    visualize_cycle(vscode_graph, vscode_cycles[idx], 
                   f"VSCode Cycle {idx+1} (Length: {len(vscode_cycles[idx])})",
                   axes[idx])
plt.tight_layout()
plt.savefig(os.path.join(output_dir, '06a_vscode_cycles_part1.png'), dpi=300, bbox_inches='tight')
print("   Saved: 06a_vscode_cycles_part1.png (cycles 1-3)")
plt.close()

# Part 2: Last 2 cycles
fig, axes = plt.subplots(1, 2, figsize=(12, 6))
for idx in range(3, min(5, len(vscode_cycles))):
    visualize_cycle(vscode_graph, vscode_cycles[idx], 
                   f"VSCode Cycle {idx+1} (Length: {len(vscode_cycles[idx])})",
                   axes[idx-3])
plt.tight_layout()
plt.savefig(os.path.join(output_dir, '06b_vscode_cycles_part2.png'), dpi=300, bbox_inches='tight')
print("   Saved: 06b_vscode_cycles_part2.png (cycles 4-5)")
plt.close()

print("\n✓ All visualizations regenerated successfully!")
print(f"Output directory: {output_dir}/")
