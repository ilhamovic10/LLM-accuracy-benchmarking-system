
# Create .gitignore
gitignore = '''# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual environments
venv/
ENV/
env/
.venv

# IDE
.vscode/
.idea/
*.swp
*.swo
*~
.DS_Store

# Environment variables
.env
.env.local

# Results and outputs
results/
outputs/
*.csv
*.json
!example_truth_dataset.json
!example_truth_dataset.csv

# Jupyter
.ipynb_checkpoints/
*.ipynb

# Logs
*.log

# Testing
.pytest_cache/
.coverage
htmlcov/

# OS
Thumbs.db
'''

with open('.gitignore', 'w') as f:
    f.write(gitignore)

print("✓ Created: .gitignore")
