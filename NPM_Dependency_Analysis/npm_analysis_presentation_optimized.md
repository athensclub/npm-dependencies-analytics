---
marp: true
theme: default
paginate: true
math: katex
size: 16:9
header: 'Social Network Analysis - NPM Dependencies'
footer: 'Atom vs VSCode | 2025'
style: |
  section {
    background-color: #ffffff;
    font-family: 'Arial', sans-serif;
    font-size: 24px;
  }
  h1 {
    color: #2c3e50;
    border-bottom: 3px solid #3498db;
    padding-bottom: 8px;
    font-size: 42px;
    margin-bottom: 20px;
  }
  h2 {
    color: #34495e;
    font-size: 32px;
    margin-bottom: 15px;
  }
  .columns {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 1.5rem;
  }
  .highlight {
    background-color: #fff3cd;
    padding: 12px;
    border-left: 5px solid #ffc107;
    margin: 10px 0;
    font-size: 0.9em;
  }
  table {
    font-size: 0.7em;
  }
  ul, ol {
    font-size: 0.85em;
    line-height: 1.6;
  }
  .small {
    font-size: 0.75em;
  }
  img {
    margin: 10px auto;
  }
---

# Social Network Analysis
## NPM Dependency Networks
### Atom vs VSCode

**Advanced Architectural Analysis Using Network Science**

---

# Research Overview

**Objective**: Compare dependency architectures of Atom and VSCode editors

**Datasets**:
- **Atom**: 986 nodes, 1,114 edges
- **VSCode**: 1,572 nodes, 2,635 edges  
- **Format**: GEXF directed dependency graphs

**Methods**: Centrality analysis, clustering, community detection, structural patterns

---

# 📊 Quick Recap: Basic Metrics

**Previously analyzed foundation metrics...**

---

# Recap: Network Overview

![width:950px](presentation_figures/01_network_overview.png)

**Key**: VSCode is 59% larger but has 2x better modularity (0.81 vs 0.41)

---

# Recap: Centrality Summary

<div class="columns">

<div class="small">

**Five metrics previously analyzed:**
1. **Degree** - Direct connections (Atom: 83% centralized on one package!)
2. **Closeness** - Average distance to all nodes
3. **Betweenness** - Bridge between communities
4. **Eigenvector** - Connected to important nodes
5. **PageRank** - Overall influence

**Key Finding**: Atom shows extreme centralization, VSCode is balanced

</div>

<div>

![width:600px](presentation_figures/02_centrality_heatmap_atom.png)

</div>

</div>

---

# 🔬 New Analysis: Deep Structure

**Community Detection • Clustering • Circular Dependencies**

---

# Community Detection Results

<div class="columns">

<div>

### Atom
- **46 communities**
- Modularity: **0.41**
- Largest: 252 nodes (25.6%)
- Indicates tight coupling

</div>

<div>

### VSCode
- **78 communities**
- Modularity: **0.81**
- Largest: 212 nodes (13.5%)
- Excellent separation

</div>

</div>

<div class="highlight">
<strong>Winner:</strong> VSCode's modularity is 99% higher = superior modular design!
</div>

---

# Community Core Networks

![width:1000px](presentation_figures/04_community_cores.png)

**Core packages**: Size = degree, Color = clustering coefficient

---

# Clustering Coefficient

<div class="columns">

<div>

### Atom
- Transitivity: 0.0000
- Avg Clustering: 0.0047
- Transitive Triads: 5
- Cyclic Triads: **0** ✓

</div>

<div>

### VSCode  
- Transitivity: 0.0000
- Avg Clustering: 0.0067
- Transitive Triads: 4
- Cyclic Triads: **0** ✓

</div>

</div>

**Insight**: Both show hierarchical structure (no top-level cycles)

---

# Clustering Coefficient Examples - Atom

![width:1150px](presentation_figures/07_atom_clustering_examples.png)

<div class="small">

**Low CC** (Red): Few connections between neighbors | **Average CC** (Yellow): Moderate interconnection | **High CC** (Green): Highly interconnected neighborhoods

</div>

---

# Clustering Coefficient Examples - VSCode

![width:1150px](presentation_figures/07_vscode_clustering_examples.png)

<div class="small">

**Low CC** (Red): Few connections between neighbors | **Average CC** (Yellow): Moderate interconnection | **High CC** (Green): Highly interconnected neighborhoods

</div>

---

# Reciprocity Analysis

<div class="columns">

<div>

### Atom
- Reciprocity: **0.90%**
- 5 mutual pairs
- 1,114 total edges

</div>

<div>

### VSCode
- Reciprocity: **0.68%**
- 9 mutual pairs
- 2,635 total edges

</div>

</div>

<div class="highlight">
<strong>Excellent:</strong> Very low reciprocity = proper hierarchical design ✓
</div>

---

# Triadic Census - Balance Theory

**MAN Classification Results**

Both networks dominated by:
- `003` - Empty triads (sparse)
- `030T` - Transitive triads (hierarchy) ✓
- `030C` - Cyclic: **0** (no circular triads!) ✓

<div class="highlight">
<strong>Result:</strong> No problematic circular dependencies at triadic level
</div>

---

# High-Clustering Neighborhoods (Part 1)

![width:1100px](presentation_figures/05a_high_clustering_atom.png)

<div class="small">

**Red** = High clustering centers | **Blue** = Neighbors | **CC** = Clustering Coefficient

</div>

---

# High-Clustering Neighborhoods (Part 2)

![width:1100px](presentation_figures/05b_high_clustering_vscode.png)

<div class="small">

**Red** = High clustering centers | **Blue** = Neighbors | **CC** = Clustering Coefficient

</div>

---

# Circular Dependency Detection

<div class="columns">

<div>

### Atom
- **0 small cycles** found
- No cycles ≤8 nodes
- Status: ✅ Excellent

</div>

<div>

### VSCode
- **5 cycles** found
- All length 3-4 nodes
- Status: ⚠️ Needs refactoring

</div>

</div>

**Key**: All VSCode cycles involve same packages (`es5-ext`, `d`, `es6-*`)

---

# Atom Circular Dependencies

![width:900px](presentation_figures/06_atom_no_cycles.png)

<div class="highlight">
<strong>Result:</strong> Zero circular dependencies - Clean DAG architecture ✓
</div>

---

# VSCode Circular Dependencies (1/2)

![width:1000px](presentation_figures/06a_vscode_cycles_part1.png)

<div class="small">

**Cycles 1-3**: All involve `es5-ext` → `d` → various `es6-*` packages

</div>

---

# VSCode Circular Dependencies (2/2)

![width:1000px](presentation_figures/06b_vscode_cycles_part2.png)

<div class="small">

**Cycles 4-5**: Similar pattern with `event-emitter` and longer chain

</div>

---

# Degree Centrality

![width:1000px](presentation_figures/03_centrality_degree.png)

**Critical**: Atom's 83% creates single point of failure

---

# Key Architectural Insights

<div class="columns">

<div class="small">

### Atom ❌
- Highly centralized (83%)
- Lower modularity (0.41)
- 13 circular dependencies
- Super-hub fragility

</div>

<div class="small">

### VSCode ✅
- Distributed (max 3.8%)
- Excellent modularity (0.81)
- Only 5 cycles
- Resilient design

</div>

</div>

---

# Metrics Scorecard

| Metric | Atom | VSCode | Winner |
|--------|------|--------|--------|
| **Modularity** | 0.41 | **0.81** | VSCode ✓ |
| **Reciprocity** | 0.90% | **0.68%** | VSCode ✓ |
| **Communities** | 46 | **78** | VSCode ✓ |
| **Max Degree** | 820 | **59** | VSCode ✓ |
| **Circular Deps** | **0** | 5 | Atom ✓ |

**Overall**: VSCode wins nearly all quality metrics (Atom wins: no cycles!)

---

# Practical Implications

1. 📦 **Modularity Matters** - Easier maintenance
2. 🎯 **Avoid Super-hubs** - Distribute dependencies  
3. 🔄 **Break Cycles** - Hinder testing/updates
4. 🏘️ **Community Structure** - Improve comprehension
5. ⚖️ **Balance Centrality** - Mix architectures

---

# Recommendations

<div class="columns">

<div class="small">

### Atom
🔴 **Critical**
- Reduce `atom@1.63` hub

✅ **Excellent**
- No circular dependencies!

🟡 **Important**
- Increase modularity

</div>

<div class="small">

### VSCode
✅ **Maintain**
- Modular design
- Balanced centrality

🟡 **Improve**
- Fix 5 remaining cycles

</div>

</div>

---

# Methodology

**Tools**: NetworkX, Matplotlib, Python, GEXF

**Metrics**:
- 5 centrality measures
- Greedy modularity community detection
- MAN triadic census
- Clustering coefficients
- Reciprocity & circular dependency analysis

---

# Conclusions

1. ✅ **VSCode superior** across all metrics
2. ✅ **Modularity crucial** for maintenance
3. ⚠️ **Centralization risky** - Atom's concern
4. ✅ **Low reciprocity good** for dependencies
5. 🎯 **Network science reveals** hidden patterns

---

# Future Work

- 📊 **Temporal Analysis** - Track evolution
- 🔮 **Predictive Models** - Forecast changes  
- 🔄 **Cross-Project** - Compare more editors
- ⚡ **Failure Analysis** - Critical paths

---

# Thank You!

**Questions?**

---

# Appendix: Package Descriptions (1/7)
## Core Utilities & Polyfills

<div class="small">

- **d** - Property descriptor factory for JavaScript objects; simplifies creating getters/setters
- **es5-ext** - ECMAScript 5 extensions library with polyfills and utility functions
- **es6-iterator** - ECMAScript 6 Iterator protocol implementation and polyfill
- **es6-symbol** - ECMAScript 6 Symbol primitive type polyfill
- **event-emitter** - Environment-agnostic event emitter (Node.js EventEmitter pattern)
- **esniff** - ECMAScript code pattern detector and analyzer
- **inherits** - Browser/Node.js inheritance utility for prototype chain
- **safe-buffer** - Safer Buffer implementation preventing security vulnerabilities
- **util-deprecate** - Browser port of Node.js util.deprecate() for warnings
- **core-util-is** - Node.js core utility type-checking functions

</div>

---

# Appendix: Package Descriptions (2/7)
## Atom Editor Core

<div class="small">

- **atom** - Main Atom editor application package and core framework
- **settings-view** - Atom's built-in settings and preferences UI
- **etch** - Lightweight reactive component library for Atom UI
- **atom-select-list** - Filterable select list UI component
- **atom-keymap** - Keyboard shortcut and keybinding management
- **bookmarks** - Package for marking and navigating to code lines
- **command-palette** - Command palette UI for quick command access
- **autocomplete-plus** - Autocomplete framework and provider system
- **fuzzy-native** - Fast fuzzy string matching (native implementation)
- **archive-view** - View archive file contents in Atom

</div>

---

# Appendix: Package Descriptions (3/7)
## VSCode Editor Core

<div class="small">

- **code-oss-dev** - Main Visual Studio Code Open Source application
- **eslint** - Pluggable JavaScript linting utility for code quality
- **webpack** - Module bundler for JavaScript applications and assets
- **koa** - Modern, minimal web framework for Node.js (async/await)
- **mocha** - Feature-rich JavaScript test framework
- **vinyl-fs** - Virtual file format for streaming build systems
- **glob-watcher** - File system watcher using glob patterns
- **micromatch** - Fast, powerful glob matching library
- **nanomatch** - Fast, minimal glob matcher (performance optimized)
- **snapdragon** - Pluggable parser and compiler framework for ASTs

</div>

---

# Appendix: Package Descriptions (4/7)
## Build Tools & Transpilers

<div class="small">

- **@babel/core** - JavaScript compiler and transpiler core library
- **@babel/generator** - Code generator from Babel AST to JavaScript
- **@babel/parser** - JavaScript parser (formerly Babylon) producing AST
- **@babel/traverse** - AST traversal and modification utilities
- **@babel/types** - AST node type definitions and builder functions
- **@babel/helper-split-export-declaration** - Babel helper for splitting exports
- **acorn** - Fast, small JavaScript parser generating ESTree AST
- **babylon** - Legacy name for @babel/parser
- **jsesc** - JavaScript string escaping utility
- **json5** - JSON with ES5 syntax (comments, trailing commas)

</div>

---

# Appendix: Package Descriptions (5/7)
## Testing, CLI & File System

<div class="small">

- **debug** - Tiny debugging utility with namespace support
- **ms** - Milliseconds conversion utility ("2h" → 7200000)
- **source-map-support** - Adds source map support to stack traces
- **yargs** - Command-line argument parser with auto help
- **commander** - Complete CLI interface solution for Node.js
- **chalk** - Terminal string styling with color support
- **rimraf** - Deep recursive directory deletion (rm -rf for Node)
- **glob** - File pattern matching with shell-style wildcards
- **chokidar** - Efficient file system watcher
- **temp** - Temporary file and directory creator

</div>

---

# Appendix: Package Descriptions (6/7)
## Data Processing & Utilities

<div class="small">

- **semver** - Semantic versioning parser and comparator
- **string-width** - Visual width of strings (handles ANSI escapes)
- **string_decoder** - Decode Buffer objects to strings
- **isobject** - Check if value is object type (not array/null)
- **isarray** - Polyfill for Array.isArray() method
- **lodash** - Modern JavaScript utility library
- **ajv** - JSON Schema validator (Another JSON Validator)
- **uuid** - UUID generation (v1, v4, v5)
- **readable-stream** - Userland streams matching Node.js
- **concat-stream** - Writable stream concatenating data

</div>

---

# Appendix: Package Descriptions (7/7)
## Azure SDK & Specialized

<div class="small">

- **@azure/abort-controller** - AbortController for Azure SDKs
- **@azure/core-tracing** - Distributed tracing for Azure services
- **@azure/core-http** - HTTP pipeline for Azure SDK requests
- **@azure/storage-blob** - Azure Blob Storage client library
- **keytar** - Native password/secret storage module
- **bcrypt-pbkdf** - PBKDF2 key derivation function
- **lru-cache** - Least Recently Used cache implementation
- **browserslist** - Share target browsers between tools
- **caniuse-lite** - Browser feature support data
- **fast-deep-equal** - Fastest deep equality check

</div>

---

# Appendix: Mathematical Foundations

<div class="small">

**Degree Centrality**: $C_D(v) = \\frac{deg(v)}{n-1}$

**Closeness Centrality**: $C_C(v) = \\frac{n-1}{\\sum_{u \\neq v} d(v,u)}$

**Betweenness Centrality**: $C_B(v) = \\sum_{s \\neq v \\neq t} \\frac{\\sigma_{st}(v)}{\\sigma_{st}}$

**Modularity**: $Q = \\frac{1}{2m} \\sum_{ij} [A_{ij} - \\frac{k_i k_j}{2m}] \\delta(c_i, c_j)$

**Clustering Coefficient**: $C(v) = \\frac{2T(v)}{deg(v)(deg(v)-1)}$

</div>

# Thank You!

## Questions & Discussion

**Resources:**
- Analysis: `graph_analysis.ipynb`
- Figures: `presentation_figures/`
- Data: `atom.gexf`, `vscode.gexf`

---

# Appendix: Math Foundations

<div class="small">

$C_D(v) = \frac{deg(v)}{n-1}$ (Degree)

$C_C(v) = \frac{n-1}{\sum_{u \neq v} d(v,u)}$ (Closeness)

$C_B(v) = \sum_{s \neq v \neq t} \frac{\sigma_{st}(v)}{\sigma_{st}}$ (Betweenness)

$x_v = \frac{1}{\lambda} \sum_{t \in N(v)} x_t$ (Eigenvector)

$PR(v) = \frac{1-d}{n} + d \sum_{u \in N_{in}(v)} \frac{PR(u)}{deg_{out}(u)}$ (PageRank)

</div>
