# Create timestamp
$Date = Get-Date -Format "yyyy-MM-dd_HH-mm"

# Stage everything
git add .

# Check whether anything changed
git diff --cached --quiet

if ($LASTEXITCODE -eq 0) {
    Write-Host "No changes to commit." -ForegroundColor Yellow
}
else {
    git commit -m "Book-Club-Hub Backup $Date"
    Write-Host "Backup complete!" -ForegroundColor Green
}

git status