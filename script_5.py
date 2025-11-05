
# Create requirements.txt
requirements = '''# Core dependencies
openai>=1.0.0
anthropic>=0.7.0

# Optional: For advanced semantic similarity (recommended)
sentence-transformers>=2.2.0
scikit-learn>=1.3.0

# For statistical analysis
scipy>=1.11.0
numpy>=1.24.0

# For better progress tracking (optional)
tqdm>=4.66.0
'''

with open('requirements.txt', 'w') as f:
    f.write(requirements)

print("✓ Created: requirements.txt")
