# 1. Initialize Git in your project folder
git init -b main

# 2. Stage all files for commit
git add .

# 3. Commit the staged files with a message
git commit -m "Initial commit"

# 4. Link your local folder to the GitHub repository
git remote add origin ```<paste-your-copied-github-url>```

# 5. Push your code to GitHub
git push -u origin main

### Once your repository is linked, you only need three commands whenever you make changes:
```
git add .
git commit -m "Describe your changes"
git push
```