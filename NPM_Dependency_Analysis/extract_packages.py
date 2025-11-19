import xml.etree.ElementTree as ET

# Load both graphs
atom_tree = ET.parse('C:/Users/Athens/Downloads/NPM_Dependency_Analysis/atom.gexf')
vscode_tree = ET.parse('C:/Users/Athens/Downloads/NPM_Dependency_Analysis/vscode.gexf')

atom_root = atom_tree.getroot()
vscode_root = vscode_tree.getroot()

# Handle namespaces
atom_ns = {'ns': atom_root.tag.split('}')[0].strip('{')} if '}' in atom_root.tag else {}
vscode_ns = {'ns': vscode_root.tag.split('}')[0].strip('{')} if '}' in vscode_root.tag else {}

# Extract all packages
atom_nodes = atom_root.findall('.//ns:node' if atom_ns else './/node', atom_ns)
vscode_nodes = vscode_root.findall('.//ns:node' if vscode_ns else './/node', vscode_ns)

atom_packages = sorted(set([n.get('label', n.get('id')).split('@')[0] for n in atom_nodes]))
vscode_packages = sorted(set([n.get('label', n.get('id')).split('@')[0] for n in vscode_nodes]))

print("=== ATOM PACKAGES ===")
print(f"Total: {len(atom_packages)}\n")
for i, pkg in enumerate(atom_packages[:100], 1):
    print(f"{i}. {pkg}")

print("\n\n=== VSCODE PACKAGES (Special focus) ===")
print(f"Total: {len(vscode_packages)}\n")

# Find specific packages mentioned by user
keywords = ['d', 'es5', 'es6', 'sver', 'event', 'symbol', 'iterator', 'emitter']
special_packages = [p for p in vscode_packages if any(kw in p.lower() for kw in keywords)]

print("Packages matching keywords (d, es5, es6, sver, event, symbol, iterator):")
for i, pkg in enumerate(special_packages[:50], 1):
    print(f"{i}. {pkg}")

# Also get top 100 VSCode packages
print("\n\nTop 100 VSCode packages:")
for i, pkg in enumerate(vscode_packages[:100], 1):
    print(f"{i}. {pkg}")
