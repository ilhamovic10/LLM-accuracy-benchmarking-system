
# Create a demo/test script that works without API keys
demo_script = '''#!/usr/bin/env python3
"""
Demo script to test the benchmarking framework without API keys
Uses mock responses to demonstrate functionality
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from benchmark_validation import (
    TruthDatasetManager,
    ModelEvaluator,
    ComparisonReporter,
    ModelResponse,
    TestCase
)
import time
import random


class DemoAPIClient:
    """Demo API client that generates mock responses"""
    
    def __init__(self, model_name: str, accuracy: float = 0.8):
        self.model_name = model_name
        self.accuracy = accuracy  # Probability of correct response
    
    def generate_response(self, prompt: str, context: str = ""):
        """Generate a mock response"""
        start_time = time.time()
        
        # Simulate API latency
        time.sleep(random.uniform(0.1, 0.3))
        
        # For demo purposes, we'll generate simple responses
        # In a real scenario, this would call the actual API
        if "capital of France" in prompt:
            response = "Paris" if random.random() < self.accuracy else "Lyon"
        elif "Romeo and Juliet" in prompt:
            response = "William Shakespeare" if random.random() < self.accuracy else "Christopher Marlowe"
        elif "60 miles" in prompt and "2.5 hours" in prompt:
            response = "150 miles" if random.random() < self.accuracy else "120 miles"
        elif "15% of 200" in prompt:
            response = "30" if random.random() < self.accuracy else "25"
        elif "even" in prompt.lower() and "function" in prompt.lower():
            response = "def is_even(n):\\n    return n % 2 == 0" if random.random() < self.accuracy else "def is_even(n):\\n    return n % 2 == 1"
        elif "spanish" in prompt.lower() and "hello" in prompt.lower():
            response = "Hola, ¿cómo estás?" if random.random() < self.accuracy else "Hola, como estas?"
        elif "sentiment" in prompt.lower() and "exceeded" in prompt.lower():
            response = "positive" if random.random() < self.accuracy else "neutral"
        elif "email" in prompt.lower():
            response = "support@example.com" if random.random() < self.accuracy else "support@example.org"
        else:
            # Generic response with some variation
            if random.random() < self.accuracy:
                response = f"Mock correct response for: {prompt[:30]}..."
            else:
                response = f"Mock incorrect response for: {prompt[:30]}..."
        
        latency_ms = (time.time() - start_time) * 1000
        
        return ModelResponse(
            model_name=self.model_name,
            response=response,
            latency_ms=round(latency_ms, 2),
            tokens_used=len(response.split())
        )


def run_demo():
    """Run a demo benchmark"""
    print("=" * 80)
    print("PROMPT ACCURACY BENCHMARKING - DEMO MODE")
    print("=" * 80)
    print("\\nThis demo uses mock responses to demonstrate the framework.")
    print("For real testing, set up API keys and use run_benchmark.py\\n")
    
    # Load example dataset
    dataset_manager = TruthDatasetManager()
    dataset_manager.load_from_json('example_truth_dataset.json')
    
    if not dataset_manager.test_cases:
        print("✗ Could not load example dataset")
        return
    
    # Create demo clients with different accuracy levels
    clients = [
        ("ChatGPT-4-Demo", DemoAPIClient("ChatGPT-4-Demo", accuracy=0.85)),
        ("Claude-3-Demo", DemoAPIClient("Claude-3-Demo", accuracy=0.90)),
        ("Generic-Model-Demo", DemoAPIClient("Generic-Model-Demo", accuracy=0.70))
    ]
    
    # Initialize evaluator and reporter
    evaluator = ModelEvaluator(passing_threshold=0.75)
    reporter = ComparisonReporter()
    
    # Run tests for each model
    for model_name, api_client in clients:
        print(f"\\n{'=' * 80}")
        print(f"Testing: {model_name}")
        print('=' * 80)
        
        model_results = []
        
        for i, test_case in enumerate(dataset_manager.test_cases, 1):
            print(f"  [{i}/{len(dataset_manager.test_cases)}] {test_case.category}: {test_case.id}", end="")
            
            # Get model response
            response = api_client.generate_response(test_case.prompt, test_case.context)
            
            # Evaluate response
            result = evaluator.evaluate(test_case, response)
            model_results.append(result)
            
            status = "✓" if result.passed else "✗"
            print(f" {status} (score: {result.semantic_score:.3f})")
        
        reporter.add_results(model_name, model_results)
    
    # Generate reports
    print("\\n" + "=" * 80)
    print("GENERATING REPORTS")
    print("=" * 80)
    
    reporter.print_comparison()
    
    # Export results
    Path("demo_results").mkdir(exist_ok=True)
    reporter.export_to_csv("demo_results/demo_results.csv")
    reporter.export_to_json("demo_results/demo_report.json")
    
    print("\\n✓ Demo complete!")
    print("\\nNext steps:")
    print("  1. Review demo_results/ directory")
    print("  2. Set up API keys (OPENAI_API_KEY, ANTHROPIC_API_KEY)")
    print("  3. Run: python run_benchmark.py --dataset example_truth_dataset.json")


if __name__ == "__main__":
    try:
        run_demo()
    except KeyboardInterrupt:
        print("\\n\\n✗ Demo interrupted by user")
    except Exception as e:
        print(f"\\n✗ Error: {str(e)}")
        import traceback
        traceback.print_exc()
'''

with open('demo.py', 'w', encoding='utf-8') as f:
    f.write(demo_script)

# Make it executable
os.chmod('demo.py', 0o755)

print("✓ Created: demo.py")
