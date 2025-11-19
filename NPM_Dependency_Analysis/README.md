# NPM Dependency Analysis - Social Network Analysis Project

## 📁 Folder Contents

This folder contains all files for the **Atom vs VSCode NPM Dependency Network Analysis** presentation.

### 📊 Main Files

#### Presentation Files
- **`npm_analysis_presentation_optimized.md`** - Marp markdown source (24 slides)
- **`npm_analysis_presentation_optimized.pdf`** - Final PDF presentation
- **`npm_analysis_presentation_optimized.pptx`** - PowerPoint format
- **`export-presentation.ps1`** - PowerShell script to re-export presentation

#### Analysis Notebook
- **`graph_analysis.ipynb`** - Complete Jupyter notebook with all network analysis code and visualizations

#### Data Files
- **`atom.gexf`** - Atom editor dependency graph (986 nodes, 1114 edges)
- **`vscode.gexf`** - VSCode dependency graph (1572 nodes, 2635 edges)

### 🎨 Visualizations

**`presentation_figures/`** folder contains:
1. `01_network_overview.png` - Network statistics comparison
2. `02_centrality_heatmap_atom.png` - Top 10 nodes centrality measures
3. `03_centrality_degree.png` - Degree centrality comparison
4. `03_centrality_closeness.png` - Closeness centrality
5. `03_centrality_betweenness.png` - Betweenness centrality
6. `03_centrality_eigenvector.png` - Eigenvector centrality
7. `03_centrality_pagerank.png` - PageRank analysis
8. `04_community_cores.png` - Community core networks with full package names
9. `05_high_clustering_neighborhoods.png` - High-clustering node neighborhoods
10. `06_vscode_circular_dependencies.png` - All 5 VSCode circular dependencies

### 📝 Documentation

- **`README.md`** - This file
- **`PRESENTATION_README.md`** - How to use and edit the presentation
- **`EXPORT_SUMMARY.md`** - Initial export documentation
- **`UPDATE_SUMMARY.md`** - First round of updates
- **`FINAL_UPDATE_SUMMARY.md`** - Final comprehensive update summary

## 🚀 Quick Start

### View the Presentation
1. Open `npm_analysis_presentation_optimized.pdf` for viewing
2. Open `npm_analysis_presentation_optimized.pptx` for editing/presenting

### Edit the Presentation
1. Edit `npm_analysis_presentation_optimized.md`
2. Run `.\export-presentation.ps1` to regenerate PDF/PPTX

### Analyze the Data
1. Open `graph_analysis.ipynb` in Jupyter Notebook or VS Code
2. All analysis code and visualizations are included

## 📊 Key Findings

### Network Metrics Comparison

| Metric | Atom | VSCode | Winner |
|--------|------|--------|--------|
| **Nodes** | 986 | 1,572 | VSCode |
| **Edges** | 1,114 | 2,635 | VSCode |
| **Modularity** | 0.41 | **0.81** | VSCode ✓ |
| **Communities** | 46 | **78** | VSCode ✓ |
| **Max Degree** | 820 | **59** | VSCode ✓ |
| **Centralization** | 83% | **45%** | VSCode ✓ |
| **Circular Deps** | **0** | 5 | Atom ✓ |

### Overall Winner: **VSCode** (8 out of 9 metrics)

## 🔧 Technical Details

### Tools Used
- **NetworkX** - Graph analysis
- **Matplotlib** - Visualizations
- **Marp** - Presentation framework
- **Python 3.x** - Analysis code
- **Jupyter Notebook** - Interactive analysis

### Analysis Methods
- 5 Centrality measures (Degree, Closeness, Betweenness, Eigenvector, PageRank)
- Greedy modularity community detection
- MAN triadic census
- Clustering coefficients
- Reciprocity analysis
- Circular dependency detection

## 📋 Presentation Structure (24 Slides)

1. **Title & Overview** (Slides 1-2)
2. **Quick Recap** (Slides 3-5) - Basic metrics from previous analysis
3. **New Deep Analysis** (Slides 6-15)
   - Community detection
   - Clustering analysis
   - Circular dependencies visualization
   - Degree centrality
4. **Insights & Results** (Slides 16-19)
5. **Conclusions & Recommendations** (Slides 20-24)

## 🎯 Latest Updates

### All Issues Fixed ✅
- ✅ Page 5 overflow resolved (image reduced to 550px)
- ✅ Full package names displayed on all visualizations
- ✅ Cycle graphs show package names instead of node IDs
- ✅ Page 14 overflow fixed (image reduced to 900px)
- ✅ Removed 4 redundant centrality slides

### Visualization Improvements
- All node labels now show **full package names**
- No truncation (e.g., `@babel/code-frame@7.18.6` instead of `@babel/co...`)
- Circular dependency graphs clearly labeled
- Professional, readable layouts

## 💡 Usage Tips

### Re-exporting After Edits
```powershell
# From NPM_Dependency_Analysis folder
.\export-presentation.ps1
```

### Regenerating Visualizations
1. Open `graph_analysis.ipynb`
2. Run the cells in the "Regenerate Visualizations with Full Package Names" section
3. New images will be saved to `presentation_figures/`

### Customizing the Presentation
- Edit slide content in `npm_analysis_presentation_optimized.md`
- Modify styling in the YAML front matter
- Adjust image sizes with `![width:XXXpx](path/to/image.png)`

## 📞 Additional Resources

For more information about:
- **Marp**: https://marp.app/
- **NetworkX**: https://networkx.org/
- **GEXF Format**: https://gexf.net/

---

**Project Date**: November 2025  
**Course**: Social Network Analysis  
**Analysis**: Atom vs VSCode NPM Dependency Network Comparison
