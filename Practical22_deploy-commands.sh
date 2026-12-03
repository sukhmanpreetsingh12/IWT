# Git Terminal Deployment Sequence for GitHub Pages
git init
git add .
git commit -m "Initial commit: Add static portfolio website for Sukhmanpreet"
git branch -M main
git remote add origin https://github.com/sukhmanpreet/my-portfolio.git
git push -u origin main

# Post-push Action on GitHub:
# 1. Navigate to Repository Settings -> Pages
# 2. Select Source: 'Deploy from a branch'
# 3. Select Branch: 'main' (root folder) and Save.
# 4. Live URL generated: https://sukhmanpreet.github.io/my-portfolio/
