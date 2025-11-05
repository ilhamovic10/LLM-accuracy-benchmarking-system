
# Create a configuration file template
config_template = '''"""
Configuration file for benchmarking
Copy this to config.py and customize
"""

# API Configuration
API_CONFIG = {
    "openai": {
        "api_key": None,  # Set via environment variable: OPENAI_API_KEY
        "model": "gpt-4",
        "temperature": 0.7,
        "max_tokens": 1024,
        "timeout": 30
    },
    "anthropic": {
        "api_key": None,  # Set via environment variable: ANTHROPIC_API_KEY
        "model": "claude-3-opus-20240229",
        "temperature": 0.7,
        "max_tokens": 1024,
        "timeout": 30
    }
}

# Evaluation Configuration
EVALUATION_CONFIG = {
    "passing_threshold": 0.75,
    "use_advanced_semantic": False,  # Requires sentence-transformers
    "semantic_model": "all-MiniLM-L6-v2",
    "case_sensitive": False,
}

# Scoring Weights (for semantic score calculation)
SCORING_WEIGHTS = {
    "similarity": 0.4,
    "word_overlap": 0.4,
    "length_penalty": 0.2
}

# Output Configuration
OUTPUT_CONFIG = {
    "results_dir": "./results",
    "export_csv": True,
    "export_json": True,
    "print_console": True,
    "timestamp_format": "%Y%m%d_%H%M%S"
}

# Dataset Configuration
DATASET_CONFIG = {
    "default_category": "general",
    "required_fields": ["id", "prompt", "ground_truth"],
    "optional_fields": ["category", "context", "metadata"]
}

# Testing Configuration
TESTING_CONFIG = {
    "max_retries": 3,
    "retry_delay": 1.0,  # seconds
    "rate_limit_delay": 0.5,  # seconds between requests
    "parallel_execution": False
}

# Logging Configuration
LOGGING_CONFIG = {
    "level": "INFO",  # DEBUG, INFO, WARNING, ERROR
    "format": "%(asctime)s - %(levelname)s - %(message)s",
    "file": None  # Set to filename to log to file
}

# Advanced Features
ADVANCED_CONFIG = {
    "enable_statistical_tests": True,  # Run t-tests, etc.
    "confidence_level": 0.95,
    "enable_category_analysis": True,
    "generate_visualizations": False  # Requires matplotlib
}
'''

with open('config_template.py', 'w', encoding='utf-8') as f:
    f.write(config_template)

print("✓ Created: config_template.py")
