# Auto-export Marp presentation to PDF and PPTX
# Usage: .\export-presentation.ps1

Write-Host "Exporting presentation to PDF and PowerPoint..." -ForegroundColor Cyan

# Export to PDF
Write-Host "`nGenerating PDF..." -ForegroundColor Yellow
npx @marp-team/marp-cli@latest npm_analysis_presentation_optimized.md --pdf --allow-local-files

# Export to PowerPoint
Write-Host "`nGenerating PowerPoint..." -ForegroundColor Yellow
npx @marp-team/marp-cli@latest npm_analysis_presentation_optimized.md --pptx --allow-local-files

# Export to HTML (bonus)
Write-Host "`nGenerating HTML..." -ForegroundColor Yellow
npx @marp-team/marp-cli@latest npm_analysis_presentation_optimized.md --html --allow-local-files

Write-Host "`n✅ Export complete!" -ForegroundColor Green
Write-Host "Generated files:" -ForegroundColor Cyan
Write-Host "  - npm_analysis_presentation_optimized.pdf" -ForegroundColor White
Write-Host "  - npm_analysis_presentation_optimized.pptx" -ForegroundColor White
Write-Host "  - npm_analysis_presentation_optimized.html" -ForegroundColor White
