
# Create the complete validation script
validation_script = '''"""
Prompt Accuracy Benchmarking System
Compares ChatGPT vs Claude responses using predefined truth datasets
Author: [Your Name]
Date: November 2025
"""

import json
import csv
import time
from datetime import datetime
from typing import List, Dict, Any, Tuple
from dataclasses import dataclass, asdict
import statistics
from difflib import SequenceMatcher


@dataclass
class TestCase:
    """Represents a single test case with ground truth"""
    id: str
    category: str
    prompt: str
    ground_truth: str
    context: str = ""
    metadata: Dict[str, Any] = None
    
    def __post_init__(self):
        if self.metadata is None:
            self.metadata = {}


@dataclass
class ModelResponse:
    """Stores response from a model"""
    model_name: str
    response: str
    latency_ms: float
    tokens_used: int = 0
    timestamp: str = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now().isoformat()


@dataclass
class EvaluationResult:
    """Stores evaluation metrics for a single test case"""
    test_id: str
    category: str
    model_name: str
    exact_match: bool
    similarity_score: float
    word_overlap_ratio: float
    length_ratio: float
    semantic_score: float
    latency_ms: float
    passed: bool
    notes: str = ""


class TruthDatasetManager:
    """Manages loading and validation of truth datasets"""
    
    def __init__(self, dataset_path: str = None):
        self.dataset_path = dataset_path
        self.test_cases: List[TestCase] = []
        
    def load_from_json(self, filepath: str) -> int:
        """Load test cases from JSON file"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
                
            for item in data.get('test_cases', []):
                test_case = TestCase(
                    id=item['id'],
                    category=item.get('category', 'general'),
                    prompt=item['prompt'],
                    ground_truth=item['ground_truth'],
                    context=item.get('context', ''),
                    metadata=item.get('metadata', {})
                )
                self.test_cases.append(test_case)
                
            print(f"✓ Loaded {len(self.test_cases)} test cases from {filepath}")
            return len(self.test_cases)
            
        except Exception as e:
            print(f"✗ Error loading dataset: {str(e)}")
            return 0
    
    def load_from_csv(self, filepath: str) -> int:
        """Load test cases from CSV file"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    test_case = TestCase(
                        id=row['id'],
                        category=row.get('category', 'general'),
                        prompt=row['prompt'],
                        ground_truth=row['ground_truth'],
                        context=row.get('context', '')
                    )
                    self.test_cases.append(test_case)
                    
            print(f"✓ Loaded {len(self.test_cases)} test cases from {filepath}")
            return len(self.test_cases)
            
        except Exception as e:
            print(f"✗ Error loading CSV: {str(e)}")
            return 0
    
    def add_test_case(self, test_case: TestCase):
        """Add a single test case"""
        self.test_cases.append(test_case)
    
    def get_by_category(self, category: str) -> List[TestCase]:
        """Filter test cases by category"""
        return [tc for tc in self.test_cases if tc.category == category]
    
    def get_categories(self) -> List[str]:
        """Get all unique categories"""
        return list(set(tc.category for tc in self.test_cases))


class EvaluationMetrics:
    """Calculate various evaluation metrics"""
    
    @staticmethod
    def exact_match(response: str, ground_truth: str, case_sensitive: bool = False) -> bool:
        """Check if response exactly matches ground truth"""
        resp = response if case_sensitive else response.lower()
        truth = ground_truth if case_sensitive else ground_truth.lower()
        return resp.strip() == truth.strip()
    
    @staticmethod
    def similarity_score(response: str, ground_truth: str) -> float:
        """Calculate sequence similarity using difflib"""
        return SequenceMatcher(None, response.lower(), ground_truth.lower()).ratio()
    
    @staticmethod
    def word_overlap_ratio(response: str, ground_truth: str) -> float:
        """Calculate word-level overlap ratio"""
        response_words = set(response.lower().split())
        truth_words = set(ground_truth.lower().split())
        
        if not truth_words:
            return 0.0
            
        intersection = response_words.intersection(truth_words)
        return len(intersection) / len(truth_words)
    
    @staticmethod
    def length_ratio(response: str, ground_truth: str) -> float:
        """Calculate length ratio (response/truth)"""
        if len(ground_truth) == 0:
            return 0.0
        return len(response) / len(ground_truth)
    
    @staticmethod
    def calculate_semantic_score(response: str, ground_truth: str) -> float:
        """
        Calculate semantic similarity score
        This is a placeholder - integrate with sentence-transformers for production
        """
        # Simple heuristic combining multiple factors
        sim = EvaluationMetrics.similarity_score(response, ground_truth)
        overlap = EvaluationMetrics.word_overlap_ratio(response, ground_truth)
        length = EvaluationMetrics.length_ratio(response, ground_truth)
        
        # Penalize if length ratio is too far from 1.0
        length_penalty = 1.0 - abs(1.0 - length) * 0.5
        length_penalty = max(0.0, min(1.0, length_penalty))
        
        semantic_score = (sim * 0.4 + overlap * 0.4 + length_penalty * 0.2)
        return round(semantic_score, 4)


class ModelEvaluator:
    """Evaluates model responses against ground truth"""
    
    def __init__(self, passing_threshold: float = 0.75):
        self.passing_threshold = passing_threshold
        self.metrics = EvaluationMetrics()
    
    def evaluate(self, test_case: TestCase, model_response: ModelResponse) -> EvaluationResult:
        """Evaluate a single model response"""
        exact = self.metrics.exact_match(model_response.response, test_case.ground_truth)
        sim = self.metrics.similarity_score(model_response.response, test_case.ground_truth)
        overlap = self.metrics.word_overlap_ratio(model_response.response, test_case.ground_truth)
        length_ratio = self.metrics.length_ratio(model_response.response, test_case.ground_truth)
        semantic = self.metrics.calculate_semantic_score(model_response.response, test_case.ground_truth)
        
        # Determine if test passed based on semantic score
        passed = semantic >= self.passing_threshold
        
        return EvaluationResult(
            test_id=test_case.id,
            category=test_case.category,
            model_name=model_response.model_name,
            exact_match=exact,
            similarity_score=sim,
            word_overlap_ratio=overlap,
            length_ratio=length_ratio,
            semantic_score=semantic,
            latency_ms=model_response.latency_ms,
            passed=passed
        )


class ComparisonReporter:
    """Generate comparison reports between models"""
    
    def __init__(self):
        self.results: Dict[str, List[EvaluationResult]] = {}
    
    def add_results(self, model_name: str, results: List[EvaluationResult]):
        """Add evaluation results for a model"""
        self.results[model_name] = results
    
    def generate_summary(self) -> Dict[str, Any]:
        """Generate summary statistics for all models"""
        summary = {}
        
        for model_name, results in self.results.items():
            if not results:
                continue
                
            summary[model_name] = {
                'total_tests': len(results),
                'passed': sum(1 for r in results if r.passed),
                'failed': sum(1 for r in results if not r.passed),
                'pass_rate': round(sum(1 for r in results if r.passed) / len(results) * 100, 2),
                'avg_similarity': round(statistics.mean(r.similarity_score for r in results), 4),
                'avg_semantic_score': round(statistics.mean(r.semantic_score for r in results), 4),
                'avg_latency_ms': round(statistics.mean(r.latency_ms for r in results), 2),
                'exact_matches': sum(1 for r in results if r.exact_match),
            }
        
        return summary
    
    def generate_category_breakdown(self) -> Dict[str, Dict[str, Any]]:
        """Generate performance breakdown by category"""
        categories = set()
        for results in self.results.values():
            categories.update(r.category for r in results)
        
        breakdown = {}
        for category in categories:
            breakdown[category] = {}
            for model_name, results in self.results.items():
                cat_results = [r for r in results if r.category == category]
                if cat_results:
                    breakdown[category][model_name] = {
                        'pass_rate': round(sum(1 for r in cat_results if r.passed) / len(cat_results) * 100, 2),
                        'avg_semantic': round(statistics.mean(r.semantic_score for r in cat_results), 4)
                    }
        
        return breakdown
    
    def export_to_csv(self, filepath: str):
        """Export all results to CSV"""
        if not self.results:
            print("✗ No results to export")
            return
        
        all_results = []
        for model_name, results in self.results.items():
            all_results.extend(results)
        
        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            if all_results:
                writer = csv.DictWriter(f, fieldnames=asdict(all_results[0]).keys())
                writer.writeheader()
                for result in all_results:
                    writer.writerow(asdict(result))
        
        print(f"✓ Exported {len(all_results)} results to {filepath}")
    
    def export_to_json(self, filepath: str):
        """Export all results to JSON"""
        export_data = {
            'timestamp': datetime.now().isoformat(),
            'summary': self.generate_summary(),
            'category_breakdown': self.generate_category_breakdown(),
            'detailed_results': {}
        }
        
        for model_name, results in self.results.items():
            export_data['detailed_results'][model_name] = [asdict(r) for r in results]
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, indent=2)
        
        print(f"✓ Exported report to {filepath}")
    
    def print_comparison(self):
        """Print comparison table to console"""
        summary = self.generate_summary()
        
        print("\\n" + "=" * 80)
        print("MODEL COMPARISON SUMMARY")
        print("=" * 80)
        
        for model_name, stats in summary.items():
            print(f"\\n{model_name}:")
            print(f"  Tests: {stats['total_tests']} | Passed: {stats['passed']} | Failed: {stats['failed']}")
            print(f"  Pass Rate: {stats['pass_rate']}%")
            print(f"  Avg Semantic Score: {stats['avg_semantic_score']}")
            print(f"  Avg Similarity: {stats['avg_similarity']}")
            print(f"  Avg Latency: {stats['avg_latency_ms']} ms")
            print(f"  Exact Matches: {stats['exact_matches']}")
        
        print("\\n" + "=" * 80)
        print("CATEGORY BREAKDOWN")
        print("=" * 80)
        
        breakdown = self.generate_category_breakdown()
        for category, model_stats in breakdown.items():
            print(f"\\n{category.upper()}:")
            for model, stats in model_stats.items():
                print(f"  {model}: {stats['pass_rate']}% pass rate, {stats['avg_semantic']} avg semantic")


class MockAPIClient:
    """Mock API client for testing (replace with real API calls)"""
    
    def __init__(self, model_name: str, api_key: str = None):
        self.model_name = model_name
        self.api_key = api_key
    
    def generate_response(self, prompt: str, context: str = "") -> ModelResponse:
        """
        Generate response from model
        REPLACE THIS with actual API calls to ChatGPT or Claude
        """
        # Simulate API call
        start_time = time.time()
        
        # Mock response (replace with actual API call)
        full_prompt = f"{context}\\n\\n{prompt}" if context else prompt
        mock_response = f"Mock response for: {prompt[:50]}..."
        
        latency = (time.time() - start_time) * 1000
        
        return ModelResponse(
            model_name=self.model_name,
            response=mock_response,
            latency_ms=round(latency, 2),
            tokens_used=len(mock_response.split())
        )


def run_benchmark(
    dataset_path: str,
    models: List[Tuple[str, Any]],
    output_dir: str = "./results",
    passing_threshold: float = 0.75
):
    """
    Run complete benchmark comparison
    
    Args:
        dataset_path: Path to truth dataset (JSON or CSV)
        models: List of (model_name, api_client) tuples
        output_dir: Directory for output files
        passing_threshold: Minimum semantic score to pass
    """
    print("\\n" + "=" * 80)
    print("PROMPT ACCURACY BENCHMARKING - Starting")
    print("=" * 80)
    
    # Load truth dataset
    dataset_manager = TruthDatasetManager()
    if dataset_path.endswith('.json'):
        dataset_manager.load_from_json(dataset_path)
    elif dataset_path.endswith('.csv'):
        dataset_manager.load_from_csv(dataset_path)
    else:
        print("✗ Unsupported file format")
        return
    
    if not dataset_manager.test_cases:
        print("✗ No test cases loaded")
        return
    
    # Initialize evaluator and reporter
    evaluator = ModelEvaluator(passing_threshold=passing_threshold)
    reporter = ComparisonReporter()
    
    # Run tests for each model
    for model_name, api_client in models:
        print(f"\\n{'=' * 80}")
        print(f"Testing: {model_name}")
        print('=' * 80)
        
        model_results = []
        
        for i, test_case in enumerate(dataset_manager.test_cases, 1):
            print(f"  [{i}/{len(dataset_manager.test_cases)}] {test_case.category}: {test_case.id}", end="")
            
            try:
                # Get model response
                response = api_client.generate_response(test_case.prompt, test_case.context)
                
                # Evaluate response
                result = evaluator.evaluate(test_case, response)
                model_results.append(result)
                
                status = "✓" if result.passed else "✗"
                print(f" {status} (score: {result.semantic_score})")
                
            except Exception as e:
                print(f" ✗ Error: {str(e)}")
        
        reporter.add_results(model_name, model_results)
    
    # Generate reports
    print("\\n" + "=" * 80)
    print("GENERATING REPORTS")
    print("=" * 80)
    
    reporter.print_comparison()
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    reporter.export_to_csv(f"{output_dir}/results_{timestamp}.csv")
    reporter.export_to_json(f"{output_dir}/report_{timestamp}.json")
    
    print("\\n✓ Benchmark complete!")


# Example usage
if __name__ == "__main__":
    # Example: Create sample dataset
    sample_dataset = {
        "test_cases": [
            {
                "id": "test_001",
                "category": "factual",
                "prompt": "What is the capital of France?",
                "ground_truth": "Paris",
                "context": ""
            },
            {
                "id": "test_002",
                "category": "reasoning",
                "prompt": "If a train travels 60 miles in 1 hour, how far does it travel in 2.5 hours?",
                "ground_truth": "150 miles",
                "context": ""
            }
        ]
    }
    
    # Save sample dataset
    with open('sample_truth_dataset.json', 'w') as f:
        json.dump(sample_dataset, f, indent=2)
    
    print("Sample dataset created: sample_truth_dataset.json")
    print("\\nTo use this framework:")
    print("1. Replace MockAPIClient with real API clients")
    print("2. Add your truth dataset")
    print("3. Run: python benchmark.py")
'''

with open('benchmark_validation.py', 'w', encoding='utf-8') as f:
    f.write(validation_script)

print("✓ Created: benchmark_validation.py")
