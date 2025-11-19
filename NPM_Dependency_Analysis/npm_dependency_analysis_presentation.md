---
marp: true
theme: default
paginate: true
math: katex
header: 'Social Network Analysis - NPM Dependency Networks'
footer: 'Atom vs VSCode | 2025'
style: |
  section {
    background-color: #ffffff;
    font-family: 'Arial', sans-serif;
  }
  h1 {
    color: #2c3e50;
    border-bottom: 3px solid #3498db;
    padding-bottom: 10px;
  }
  h2 {
    color: #34495e;
  }
  .columns {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 1rem;
  }
  .highlight {
    background-color: #fff3cd;
    padding: 10px;
    border-left: 4px solid #ffc107;
  }
  table {
    font-size: 0.8em;
  }
---

# Social Network Analysis
## NPM Dependency Networks: Atom vs VSCode

**A Comprehensive Network Analysis Study**

- Analyzing package dependency structures
- Comparing two major code editors
- Understanding architectural patterns through network science

---

# Research Overview

## Objective
Analyze and compare the dependency network structures of Atom and VSCode editors using advanced social network analysis techniques.

## Datasets
- **Atom Editor**: 986 nodes, 1,114 edges
- **VSCode Editor**: 1,572 nodes, 2,635 edges
- **Format**: GEXF (Graph Exchange XML Format)
- **Type**: Directed dependency graphs

---

# Network Statistics Comparison

<div class="columns">

<div>

### Atom Editor
- **Nodes**: 986 packages
- **Edges**: 1,114 dependencies
- **Density**: 0.001147
- **Avg Degree**: 2.26
- **Max Degree**: 820
- **Communities**: 46
- **Modularity**: 0.4082

</div>

<div>

### VSCode Editor
- **Nodes**: 1,572 packages
- **Edges**: 2,635 dependencies
- **Density**: 0.001067
- **Avg Degree**: 3.35
- **Max Degree**: 59
- **Communities**: 78
- **Modularity**: 0.8141

</div>

</div>

---

# Key Findings Overview

<div class="highlight">

**VSCode shows better modular architecture:**
- Higher modularity (0.8141 vs 0.4082)
- More balanced degree distribution
- Better community structure (78 vs 46 communities)

**Atom shows high centralization:**
- One super-hub with degree 820
- Lower modularity indicates tighter coupling
- Fewer, larger communities

</div>

---

# Network Overview Comparison

![width:1100px](presentation_figures/01_network_overview.png)

**Key Insight**: VSCode has 59% more nodes and 136% more edges, yet maintains better modularity

---

# Centrality Measures - Top Packages

## Five Key Metrics Analyzed:
1. **Degree Centrality**: Direct connections
2. **Closeness Centrality**: Average distance to all nodes
3. **Betweenness Centrality**: Bridge between communities
4. **Eigenvector Centrality**: Connected to important nodes
5. **PageRank**: Overall influence in network

---

# Atom - Centrality Analysis

![width:1100px](presentation_figures/02_centrality_heatmap_atom.png)

**Key Observations:**
- `etch` and `string-width` show highest eigenvector centrality
- Low betweenness suggests limited bridging roles
- PageRank values are relatively uniform

---

# Degree Centrality - Top 5 Comparison

![width:1100px](presentation_figures/03_centrality_degree.png)

**Analysis**: 
- Atom: Extreme centralization with `atom@1.63` at 83.2%!
- VSCode: Most balanced with highest at only 3.8%
- **Winner**: VSCode's distributed architecture is more resilient

---

# Closeness Centrality - Proximity to All Nodes

![width:1100px](presentation_figures/03_centrality_closeness.png)

**Interpretation**:
- Measures average distance to all other nodes
- Higher values = more centrally located in network
- Both show similar patterns to degree centrality

---

# Betweenness Centrality - Bridge Packages

![width:1100px](presentation_figures/03_centrality_betweenness.png)

**Key Finding**:
- Identifies critical "bridge" packages between communities
- `settings-view` (Atom) and `mocha` (VSCode) are key connectors
- These packages are critical for information flow

---

# Eigenvector Centrality - Connected to Important Nodes

![width:1100px](presentation_figures/03_centrality_eigenvector.png)

**Analysis**:
- Measures influence based on connections to other influential nodes
- `etch` (Atom) shows highest influence (0.87)
- `es5-ext` (VSCode) leads at 0.59
- Quality of connections matters, not just quantity

---

# PageRank - Overall Influence

![width:1100px](presentation_figures/03_centrality_pagerank.png)

**Google's Algorithm Applied to Dependencies**:
- Simulates random walk through dependency network
- Higher PageRank = more likely to be reached
- Both networks show concentrated influence in few packages

---

# Degree Centrality - Top 5 Comparison

<div class="columns">

<div>

### Atom
1. `atom@1.63` - 0.832
2. `assert-plus@1.0.0` - 0.061
3. `json-schema@0.4.0` - 0.054
4. `verror@1.10.1` - 0.041
5. `extsprintf@1.4.1` - 0.030

</div>

<div>

### VSCode
1. `glob-parent@5.1.2` - 0.038
2. `debug@4.3.4` - 0.031
3. `is-extglob@2.1.1` - 0.028
4. `ms@2.1.2` - 0.027
5. `is-glob@4.0.3` - 0.026

</div>

</div>

**Analysis**: Atom has extreme centralization (83.2%!), VSCode is more balanced

---

# Clustering Coefficient Analysis

## Measuring Local Cohesion

<div class="columns">

<div>

### Atom
- **Transitivity**: 0.000000
- **Avg Clustering**: 0.004651
- **Directed Triads**: 5 total
  - Transitive (030T): 5
  - Cyclic (030C): 0
- **Undirected Triangles**: 3

</div>

<div>

### VSCode  
- **Transitivity**: 0.000000
- **Avg Clustering**: 0.006667
- **Directed Triads**: 4 total
  - Transitive (030T): 4
  - Cyclic (030C): 0
- **Undirected Triangles**: 18

</div>

</div>

**Interpretation**: Both show hierarchical structure (no cyclic dependencies in top triads)

---

# Reciprocity Analysis

## Mutual Dependencies

<div class="columns">

<div>

### Atom
- **Overall Reciprocity**: 0.008952
- **Reciprocal Pairs**: 5
- **Total Edges**: 1,114
- **Percentage**: 0.90%

</div>

<div>

### VSCode
- **Overall Reciprocity**: 0.006464
- **Reciprocal Pairs**: 9
- **Total Edges**: 2,635
- **Percentage**: 0.68%

</div>

</div>

**Finding**: Very low reciprocity in both → Good hierarchical dependency design ✓

---

# Triadic Census - Balance Theory

## MAN Classification of Triads

**Both networks show healthy patterns:**
- Dominated by `003` (empty triads) - sparse networks
- Transitive triads (`030T`) indicate proper hierarchy
- **No cyclic triads** (`030C`) - excellent architectural design!

**Atom Top Triads**: 003, 102, 012, 021D, 111D
**VSCode Top Triads**: 003, 102, 012, 021D, 111D

Similar structural patterns across both projects

---

# Community Detection

## Modular Structure Analysis

**Algorithm Used**: Greedy Modularity Maximization

<div class="columns">

<div>

### Atom
- **Communities**: 46
- **Modularity**: 0.4082
- **Largest Community**: 252 nodes (25.6%)

</div>

<div>

### VSCode
- **Communities**: 78  
- **Modularity**: 0.8141
- **Largest Community**: 212 nodes (13.5%)

</div>

</div>

**Winner**: VSCode has superior modular design with much higher modularity score

---

# Community Core Networks

**Analyzing the heart of each ecosystem:**

![width:1100px](presentation_figures/04_community_cores.png)

- Node size = degree centrality
- Color = clustering coefficient
- Shows top 15 most central nodes from largest community

---

# Circular Dependency Detection

## Finding Problematic Cycles

<div class="columns">

<div>

### Atom
- **Cycles Found**: 13 circular dependencies
- **Lengths**: 3-8 nodes
- **Status**: ⚠️ Moderate concern

Example cycle:
`string-width → etch → yargs → wrap-ansi → ...`

</div>

<div>

### VSCode
- **Cycles Found**: 5 circular dependencies
- **Lengths**: 3-7 nodes
- **Status**: ✓ Better managed

Example cycle:
`@azure/abort-controller → @azure/core-tracing → tslib → ...`

</div>

</div>

**Recommendation**: Both projects should refactor circular dependencies

---

# High-Clustering Neighborhoods

**Deep-dive into tightly interconnected modules:**

![width:1100px](presentation_figures/05_high_clustering_neighborhoods.png)

Red nodes = high clustering coefficient centers
Blue nodes = neighborhood members

These represent:
- Core functional modules
- Potential refactoring candidates
- Critical integration points

---

# Structural Similarity Analysis

## Jaccard Similarity on Node Neighborhoods

**Top Similar Pairs (Atom):**
1. Packages with identical dependency patterns
2. Structurally equivalent nodes
3. Potential redundancy indicators

**Top Similar Pairs (VSCode):**
1. More diverse similarity patterns
2. Less redundancy overall
3. Better separation of concerns

**Application**: Identify opportunities for dependency consolidation

---

# Key Architectural Insights

<div class="highlight">

## Atom Architecture
- **Highly centralized** around core packages
- **Lower modularity** suggests tighter coupling
- **More circular dependencies** (13 cycles)
- Single super-hub creates fragility

## VSCode Architecture  
- **Better distributed** dependencies
- **High modularity** (0.8141) indicates excellent design
- **Fewer cycles** (5 cycles)
- More resilient to package failures

</div>

---

# Network Metrics Summary Table

| Metric | Atom | VSCode | Winner |
|--------|------|--------|--------|
| Modularity | 0.4082 | **0.8141** | VSCode |
| Reciprocity | 0.90% | **0.68%** | VSCode |
| Communities | 46 | **78** | VSCode |
| Max Degree | 820 | **59** | VSCode |
| Circular Deps | 13 | **5** | VSCode |
| Avg Clustering | 0.004651 | **0.006667** | VSCode |

**Overall**: VSCode demonstrates superior architectural design

---

# Practical Implications

## For Software Architecture:

1. **Modularity Matters**: Higher modularity = easier maintenance
2. **Avoid Super-hubs**: Distribute dependencies across packages
3. **Break Cycles**: Circular dependencies hinder testing & updates
4. **Community Structure**: Clear modules improve comprehension
5. **Balance Centrality**: Mix of hub-and-spoke with distributed design

---

# Recommendations

## For Atom Project:
- 🔴 **Critical**: Reduce dependency on `atom@1.63` super-hub
- 🟡 **Important**: Refactor 13 circular dependency cycles  
- 🟡 **Important**: Increase modularity by splitting large communities
- 🟢 **Nice to have**: Follow VSCode's community structure pattern

## For VSCode Project:
- 🟢 **Excellent**: Maintain current modular design
- 🟡 **Improve**: Address remaining 5 circular dependencies
- 🟢 **Good**: Continue balanced centrality approach

---

# Research Methodology

## Tools & Techniques:
- **NetworkX**: Graph analysis library
- **GEXF Format**: Graph data storage
- **Matplotlib**: Visualization
- **Python**: Data processing

## Metrics Applied:
- Centrality measures (5 types)
- Community detection (Greedy Modularity)
- Triadic census (MAN classification)
- Clustering coefficients (directed & undirected)
- Reciprocity analysis
- Circular dependency detection

---

# Limitations & Future Work

## Current Limitations:
- Static snapshot analysis (no temporal evolution)
- Package versions not deeply analyzed
- External dependencies not included
- No runtime performance correlation

## Future Research Directions:
- **Temporal Analysis**: Track network evolution over time
- **Predictive Modeling**: Forecast breaking changes
- **Cross-Project Comparison**: Analyze more editors
- **Failure Analysis**: Identify critical dependency paths

---

# Conclusions

## Key Takeaways:

1. **VSCode demonstrates superior network architecture** across all metrics
2. **Modularity is crucial** for maintainable codebases
3. **Centralization creates risk** - Atom's super-hub is a concern
4. **Low reciprocity is good** for dependency networks
5. **Network science provides actionable insights** for software engineering

## Final Thought:
*Treating software dependencies as social networks reveals hidden structural patterns that traditional metrics miss.*

---

# Thank You!

## Questions & Discussion

**Contact Information:**
- Analysis Code: `graph_analysis.ipynb`
- Visualizations: `presentation_figures/`
- Data: `atom.gexf`, `vscode.gexf`

**Tools Used:**
- NetworkX, Matplotlib, Python
- Marp for presentation
- Gephi for initial exploration

---

# Appendix: Additional Metrics

## Degree Distribution Statistics

**Atom:**
- Mean: 2.26 | Median: 1 | Std Dev: 26.1

**VSCode:**
- Mean: 3.35 | Median: 2 | Std Dev: 3.7

**Observation**: VSCode's lower standard deviation indicates more stable, predictable dependency structure

---

# Appendix: Centrality Equations

**Degree Centrality**: $C_D(v) = \frac{deg(v)}{n-1}$

**Closeness Centrality**: $C_C(v) = \frac{n-1}{\sum_{u \neq v} d(v,u)}$

**Betweenness Centrality**: $C_B(v) = \sum_{s \neq v \neq t} \frac{\sigma_{st}(v)}{\sigma_{st}}$

**Eigenvector Centrality**: $x_v = \frac{1}{\lambda} \sum_{t \in N(v)} x_t$

**PageRank**: $PR(v) = \frac{1-d}{n} + d \sum_{u \in N_{in}(v)} \frac{PR(u)}{deg_{out}(u)}$
