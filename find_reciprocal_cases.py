"""
Find and visualize all reciprocal (mutual) dependency cases in Atom and VSCode
"""

import networkx as nx
import matplotlib.pyplot as plt
import xml.etree.ElementTree as ET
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

def find_reciprocal_pairs(G):
    """Find all pairs of nodes with mutual edges (A->B and B->A)"""
    reciprocal_pairs = []
    seen = set()
    
    for u, v in G.edges():
        if G.has_edge(v, u):  # Check if reverse edge exists
            pair = tuple(sorted([u, v]))
            if pair not in seen:
                reciprocal_pairs.append((u, v))
                seen.add(pair)
    
    return reciprocal_pairs

def plot_reciprocal_case(G, node1, node2, ax, title):
    """Plot a reciprocal dependency case with context"""
    # Get neighbors of both nodes
    neighbors1 = set(list(G.neighbors(node1)) + list(G.predecessors(node1)))
    neighbors2 = set(list(G.neighbors(node2)) + list(G.predecessors(node2)))
    
    # Create subgraph with the two reciprocal nodes and their immediate neighbors
    subgraph_nodes = {node1, node2} | neighbors1 | neighbors2
    subgraph = G.subgraph(subgraph_nodes)
    
    # Layout
    pos = nx.spring_layout(subgraph, k=2, iterations=50, seed=42)
    
    # Draw all edges
    normal_edges = [(u, v) for u, v in subgraph.edges() 
                   if not ((u == node1 and v == node2) or (u == node2 and v == node1))]
    reciprocal_edges = [(u, v) for u, v in subgraph.edges() 
                       if (u == node1 and v == node2) or (u == node2 and v == node1)]
    
    # Draw normal edges
    nx.draw_networkx_edges(subgraph, pos, edgelist=normal_edges, ax=ax,
                          edge_color='lightgray',
                          arrows=True,
                          arrowsize=12,
                          width=1.0,
                          alpha=0.4)
    
    # Draw reciprocal edges in RED
    nx.draw_networkx_edges(subgraph, pos, edgelist=reciprocal_edges, ax=ax,
                          edge_color='red',
                          arrows=True,
                          arrowsize=15,
                          width=3.0,
                          alpha=0.9,
                          connectionstyle='arc3,rad=0.2')
    
    # Node colors
    node_colors = []
    for n in subgraph.nodes():
        if n == node1 or n == node2:
            node_colors.append('orange')  # Reciprocal pair
        else:
            node_colors.append('lightblue')  # Neighbors
    
    node_sizes = [500 if n in [node1, node2] else 200 for n in subgraph.nodes()]
    
    nx.draw_networkx_nodes(subgraph, pos, ax=ax,
                          node_color=node_colors,
                          node_size=node_sizes,
                          edgecolors='black',
                          linewidths=2)
    
    # Labels with background
    labels = {n: G.nodes[n].get('label', n).split('@')[0][:20] 
             for n in subgraph.nodes()}
    
    for node, (x, y) in pos.items():
        ax.text(x, y, labels[node], 
               fontsize=8 if node in [node1, node2] else 6, 
               fontweight='bold',
               ha='center', va='center',
               bbox=dict(boxstyle='round,pad=0.3', 
                        facecolor='white', 
                        edgecolor='red' if node in [node1, node2] else 'gray',
                        linewidth=2 if node in [node1, node2] else 1,
                        alpha=0.9))
    
    label1 = G.nodes[node1].get('label', node1).split('@')[0]
    label2 = G.nodes[node2].get('label', node2).split('@')[0]
    ax.set_title(f'{title}\n{label1[:25]} ↔ {label2[:25]}',
                fontsize=10, fontweight='bold')
    ax.axis('off')

print("Loading graphs...")
atom_graph = load_gexf_graph('NPM_Dependency_Analysis/atom.gexf')
vscode_graph = load_gexf_graph('NPM_Dependency_Analysis/vscode.gexf')

print(f"\nAtom: {atom_graph.number_of_nodes()} nodes, {atom_graph.number_of_edges()} edges")
print(f"VSCode: {vscode_graph.number_of_nodes()} nodes, {vscode_graph.number_of_edges()} edges")

# Find reciprocal pairs
print("\nFinding reciprocal pairs...")
atom_reciprocal = find_reciprocal_pairs(atom_graph)
vscode_reciprocal = find_reciprocal_pairs(vscode_graph)

print(f"\nAtom reciprocal pairs found: {len(atom_reciprocal)}")
for u, v in atom_reciprocal:
    label_u = atom_graph.nodes[u].get('label', u)
    label_v = atom_graph.nodes[v].get('label', v)
    print(f"  - {label_u} ↔ {label_v}")

print(f"\nVSCode reciprocal pairs found: {len(vscode_reciprocal)}")
for u, v in vscode_reciprocal:
    label_u = vscode_graph.nodes[u].get('label', u)
    label_v = vscode_graph.nodes[v].get('label', v)
    print(f"  - {label_u} ↔ {label_v}")

# Calculate reciprocity
atom_reciprocity = nx.reciprocity(atom_graph)
vscode_reciprocity = nx.reciprocity(vscode_graph)
print(f"\nAtom reciprocity: {atom_reciprocity:.4f} ({atom_reciprocity*100:.2f}%)")
print(f"VSCode reciprocity: {vscode_reciprocity:.4f} ({vscode_reciprocity*100:.2f}%)")

# Create visualizations
if atom_reciprocal:
    print("\n1. Creating Atom reciprocal cases visualization...")
    n_cases = len(atom_reciprocal)
    cols = min(3, n_cases)
    rows = (n_cases + cols - 1) // cols
    
    fig = plt.figure(figsize=(6*cols, 5*rows))
    fig.suptitle(f'Atom - All Reciprocal Dependencies ({n_cases} cases)\nRed arrows = Mutual dependencies (NPM should not allow this!)', 
                fontsize=14, fontweight='bold', y=0.98)
    
    for idx, (u, v) in enumerate(atom_reciprocal):
        ax = plt.subplot(rows, cols, idx + 1)
        plot_reciprocal_case(atom_graph, u, v, ax, f'Case {idx+1}')
    
    plt.tight_layout()
    plt.savefig('NPM_Dependency_Analysis/presentation_figures/08_atom_reciprocal_cases.png', 
                dpi=300, bbox_inches='tight')
    print("✓ Saved: 08_atom_reciprocal_cases.png")
    plt.close()
else:
    print("\n1. No reciprocal cases found in Atom")

if vscode_reciprocal:
    print("\n2. Creating VSCode reciprocal cases visualization...")
    n_cases = len(vscode_reciprocal)
    cols = min(3, n_cases)
    rows = (n_cases + cols - 1) // cols
    
    fig = plt.figure(figsize=(6*cols, 5*rows))
    fig.suptitle(f'VSCode - All Reciprocal Dependencies ({n_cases} cases)\nRed arrows = Mutual dependencies (NPM should not allow this!)', 
                fontsize=14, fontweight='bold', y=0.98)
    
    for idx, (u, v) in enumerate(vscode_reciprocal):
        ax = plt.subplot(rows, cols, idx + 1)
        plot_reciprocal_case(vscode_graph, u, v, ax, f'Case {idx+1}')
    
    plt.tight_layout()
    plt.savefig('NPM_Dependency_Analysis/presentation_figures/08_vscode_reciprocal_cases.png', 
                dpi=300, bbox_inches='tight')
    print("✓ Saved: 08_vscode_reciprocal_cases.png")
    plt.close()
else:
    print("\n2. No reciprocal cases found in VSCode")

print("\n✓ All reciprocal cases visualized!")
