"""
Analyze the generated image to see what's actually there
"""
from PIL import Image
import matplotlib.pyplot as plt

# Load and display the image
img_path = 'NPM_Dependency_Analysis/presentation_figures/07_vscode_clustering_examples.png'
img = Image.open(img_path)

print(f"Image size: {img.size}")
print(f"Image mode: {img.mode}")
print(f"Image format: {img.format}")

# Display the image
plt.figure(figsize=(20, 12))
plt.imshow(img)
plt.axis('off')
plt.title('VSCode Clustering Examples - Current State')
plt.tight_layout()
plt.savefig('NPM_Dependency_Analysis/temp_preview.png', dpi=100, bbox_inches='tight')
print("\n✓ Preview saved to: NPM_Dependency_Analysis/temp_preview.png")

# Also show a zoomed in portion to check label quality
fig, axes = plt.subplots(1, 3, figsize=(18, 6))

# Get image dimensions
width, height = img.size
third_height = height // 3

# Show top, middle, bottom rows
for idx, (ax, row_name, start_y) in enumerate([
    (axes[0], 'Top Row (Low CC)', 0),
    (axes[1], 'Middle Row (Avg CC)', third_height),
    (axes[2], 'Bottom Row (High CC)', 2 * third_height)
]):
    cropped = img.crop((0, start_y, width, start_y + third_height))
    ax.imshow(cropped)
    ax.set_title(row_name, fontsize=12, fontweight='bold')
    ax.axis('off')

plt.tight_layout()
plt.savefig('NPM_Dependency_Analysis/temp_preview_rows.png', dpi=100, bbox_inches='tight')
print("✓ Row preview saved to: NPM_Dependency_Analysis/temp_preview_rows.png")

print("\nPlease check the preview images to see if labels are visible.")
plt.close('all')
