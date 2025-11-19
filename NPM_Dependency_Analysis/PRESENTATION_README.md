# Social Network Analysis Presentation
## NPM Dependency Networks: Atom vs VSCode

### Files Created

1. **npm_dependency_analysis_presentation.md** - Marp presentation slides
2. **presentation_figures/** - Directory containing all visualizations
3. **graph_analysis.ipynb** - Jupyter notebook with full analysis

### Presentation Figures Generated

All figures are saved in `presentation_figures/` directory:

1. `01_network_overview.png` - Network statistics comparison
2. `02_centrality_heatmap_atom.png` - Centrality measures heatmap
3. `03_centrality_degree.png` - Degree centrality comparison
4. `03_centrality_closeness.png` - Closeness centrality comparison
5. `03_centrality_betweenness.png` - Betweenness centrality comparison
6. `03_centrality_eigenvector.png` - Eigenvector centrality comparison
7. `03_centrality_pagerank.png` - PageRank comparison
8. `04_community_cores.png` - Community core networks
9. `05_high_clustering_neighborhoods.png` - High-clustering subgraphs

### How to Use the Presentation

#### Option 1: View in VS Code (Recommended)
1. Install Marp extension for VS Code
2. Open `npm_dependency_analysis_presentation.md`
3. Click the preview button (or use Ctrl+Shift+V)
4. Present directly from VS Code

#### Option 2: Export to PDF/PPTX
1. Open `npm_dependency_analysis_presentation.md` in VS Code with Marp extension
2. Click the Marp icon in the editor
3. Select "Export slide deck..."
4. Choose format: PDF, PPTX, or HTML

#### Option 3: Use Marp CLI
```bash
# Install Marp CLI
npm install -g @marp-team/marp-cli

# Export to PDF
marp npm_dependency_analysis_presentation.md --pdf

# Export to PowerPoint
marp npm_dependency_analysis_presentation.md --pptx

# Export to HTML
marp npm_dependency_analysis_presentation.md --html
```

### Presentation Structure

1. **Introduction** (Slides 1-3)
   - Title and objectives
   - Research overview
   - Network statistics comparison

2. **Key Findings** (Slides 4-6)
   - Overview of main discoveries
   - Network comparison visualization
   - Centrality heatmap

3. **Centrality Analysis** (Slides 7-12)
   - Degree centrality with visualizations
   - Closeness centrality
   - Betweenness centrality
   - Eigenvector centrality
   - PageRank

4. **Advanced Network Metrics** (Slides 13-18)
   - Clustering coefficient
   - Reciprocity analysis
   - Triadic census
   - Community detection

5. **Deep-Dive Analysis** (Slides 19-21)
   - Community core networks
   - Circular dependencies
   - High-clustering neighborhoods

6. **Insights & Recommendations** (Slides 22-25)
   - Architectural insights
   - Practical implications
   - Recommendations for both projects

7. **Conclusion** (Slides 26-28)
   - Key takeaways
   - Methodology
   - Future work

8. **Appendix** (Slides 29-30)
   - Additional statistics
   - Mathematical equations

### Key Points to Emphasize

1. **VSCode's Superior Architecture**
   - Higher modularity (0.8141 vs 0.4082)
   - More balanced degree distribution
   - Better community structure

2. **Atom's Centralization Issue**
   - Super-hub at 83.2% degree centrality
   - Creates single point of failure
   - Lower modularity indicates tight coupling

3. **Both Show Good Practices**
   - Low reciprocity (hierarchical design)
   - Transitive triads (proper hierarchy)
   - Minimal cyclic dependencies in triadic census

4. **Actionable Insights**
   - Modularity matters for maintainability
   - Avoid super-hubs in dependency graphs
   - Break circular dependencies
   - Balance centrality across packages

### Tips for Presenting

1. **Timing**: ~30-40 minutes for full presentation
2. **Focus Areas**: 
   - Spend extra time on centrality visualizations (very visual)
   - Emphasize the modularity difference (key finding)
   - Use community cores slide to show architectural patterns

3. **Q&A Preparation**:
   - Be ready to explain network metrics
   - Have notebook ready for live demos
   - Prepare examples of specific packages

### Additional Resources

- **Marp Documentation**: https://marp.app/
- **NetworkX Documentation**: https://networkx.org/
- **Gephi**: https://gephi.org/ (for interactive visualization)

### Customization

To customize the presentation:
1. Edit the Markdown file directly
2. Change theme by modifying `theme:` in front matter
3. Adjust images by changing `![width:XXXpx]` values
4. Add custom CSS in the `style:` section

### Contact & Credits

**Analysis Tools**: NetworkX, Matplotlib, Python
**Presentation**: Marp (Markdown Presentation Ecosystem)
**Data**: GEXF graph files from Atom and VSCode projects

---

**Good luck with your presentation! 🎉**
