# Create timestamp
$Date = Get-Date -Format "yyyy-MM-dd_HH-mm"

git add .

git diff --cached --quiet

if ($LASTEXITCODE -eq 0) {
    Write-Host "No changes to commit." -ForegroundColor Yellow
}
else {
    git commit -m "Book-Club-Hub Backup $Date"
    git push origin master
    Write-Host "Backup pushed to GitHub!" -ForegroundColor Green
}

git status