
# Create main runner script
runner_script = '''#!/usr/bin/env python3
"""
Main runner script for Prompt Accuracy Benchmarking
Usage: python run_benchmark.py --dataset path/to/dataset.json
"""

import argparse
import os
import sys
from pathlib import Path

from benchmark_validation import run_benchmark
from api_integration import create_api_clients_from_env


def main():
    parser = argparse.ArgumentParser(
        description="Run prompt accuracy benchmarking between ChatGPT and Claude"
    )
    parser.add_argument(
        "--dataset",
        type=str,
        required=True,
        help="Path to truth dataset (JSON or CSV)"
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default="./results",
        help="Output directory for results (default: ./results)"
    )
    parser.add_argument(
        "--threshold",
        type=float,
        default=0.75,
        help="Passing threshold for semantic score (default: 0.75)"
    )
    parser.add_argument(
        "--models",
        type=str,
        nargs="+",
        default=["chatgpt", "claude"],
        help="Models to test (default: chatgpt claude)"
    )
    
    args = parser.parse_args()
    
    # Validate dataset path
    if not os.path.exists(args.dataset):
        print(f"✗ Dataset file not found: {args.dataset}")
        sys.exit(1)
    
    # Create output directory
    Path(args.output_dir).mkdir(parents=True, exist_ok=True)
    
    # Initialize API clients
    print("Initializing API clients...")
    all_clients = create_api_clients_from_env()
    
    if not all_clients:
        print("\\n✗ No API clients available. Please set environment variables:")
        print("  export OPENAI_API_KEY='your-openai-key'")
        print("  export ANTHROPIC_API_KEY='your-anthropic-key'")
        sys.exit(1)
    
    # Filter clients based on requested models
    selected_clients = []
    for model_name, client in all_clients:
        model_lower = model_name.lower()
        if any(m.lower() in model_lower for m in args.models):
            selected_clients.append((model_name, client))
    
    if not selected_clients:
        print(f"✗ No matching clients found for models: {args.models}")
        sys.exit(1)
    
    print(f"\\nRunning benchmark with:")
    print(f"  Dataset: {args.dataset}")
    print(f"  Models: {[m for m, _ in selected_clients]}")
    print(f"  Output: {args.output_dir}")
    print(f"  Threshold: {args.threshold}")
    
    # Run benchmark
    run_benchmark(
        dataset_path=args.dataset,
        models=selected_clients,
        output_dir=args.output_dir,
        passing_threshold=args.threshold
    )


if __name__ == "__main__":
    main()
'''

with open('run_benchmark.py', 'w', encoding='utf-8') as f:
    f.write(runner_script)

# Make it executable
os.chmod('run_benchmark.py', 0o755)

print("✓ Created: run_benchmark.py")
