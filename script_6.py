
# Create comprehensive README
readme = '''# Prompt Accuracy Benchmarking Project

A comprehensive Python-based validation system to compare ChatGPT vs Claude responses using predefined truth datasets.

## 🎯 Features

- **Multiple Evaluation Metrics**
  - Exact match scoring
  - Sequence similarity (Levenshtein-based)
  - Word overlap ratio
  - Semantic similarity scoring
  - Response length analysis

- **Flexible Truth Datasets**
  - JSON and CSV format support
  - Category-based organization
  - Context and metadata support
  - Easy to extend and customize

- **Comprehensive Reporting**
  - Side-by-side model comparison
  - Category-level performance breakdown
  - Statistical summaries
  - Export to CSV and JSON
  - Console visualization

- **Production Ready**
  - Real API integration (OpenAI & Anthropic)
  - Error handling and retries
  - Configurable thresholds
  - Environment-based configuration

## 📦 Installation

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/prompt-accuracy-benchmark.git
cd prompt-accuracy-benchmark
```

### 2. Create virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\\Scripts\\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up API keys
```bash
# Linux/Mac
export OPENAI_API_KEY='your-openai-api-key'
export ANTHROPIC_API_KEY='your-anthropic-api-key'

# Windows
set OPENAI_API_KEY=your-openai-api-key
set ANTHROPIC_API_KEY=your-anthropic-api-key
```

Or create a `.env` file:
```
OPENAI_API_KEY=your-openai-api-key
ANTHROPIC_API_KEY=your-anthropic-api-key
```

## 🚀 Quick Start

### Run with example dataset
```bash
python run_benchmark.py --dataset example_truth_dataset.json
```

### Run with custom dataset
```bash
python run_benchmark.py --dataset path/to/your/dataset.json --output-dir ./my_results
```

### Customize passing threshold
```bash
python run_benchmark.py --dataset data.json --threshold 0.8
```

### Test specific models only
```bash
python run_benchmark.py --dataset data.json --models chatgpt
python run_benchmark.py --dataset data.json --models claude
python run_benchmark.py --dataset data.json --models chatgpt claude
```

## 📊 Truth Dataset Format

### JSON Format
```json
{
  "metadata": {
    "name": "My Dataset",
    "version": "1.0"
  },
  "test_cases": [
    {
      "id": "test_001",
      "category": "factual",
      "prompt": "What is the capital of France?",
      "ground_truth": "Paris",
      "context": "",
      "metadata": {"difficulty": "easy"}
    }
  ]
}
```

### CSV Format
```csv
id,category,prompt,ground_truth,context
test_001,factual,What is the capital of France?,Paris,
test_002,reasoning,If 2+2=4 what is 2+3?,5,Use basic arithmetic
```

## 📁 Project Structure

```
prompt-accuracy-benchmark/
├── benchmark_validation.py   # Core validation framework
├── api_integration.py         # API clients for ChatGPT & Claude
├── run_benchmark.py          # Main runner script
├── requirements.txt          # Python dependencies
├── example_truth_dataset.json # Example dataset (JSON)
├── example_truth_dataset.csv  # Example dataset (CSV)
├── results/                  # Output directory (created automatically)
│   ├── results_YYYYMMDD_HHMMSS.csv
│   └── report_YYYYMMDD_HHMMSS.json
└── README.md                 # This file
```

## 🔧 Core Components

### 1. TruthDatasetManager
Manages loading and organization of truth datasets.

```python
from benchmark_validation import TruthDatasetManager, TestCase

manager = TruthDatasetManager()
manager.load_from_json('dataset.json')

# Add custom test case
test_case = TestCase(
    id="custom_001",
    category="custom",
    prompt="Your prompt here",
    ground_truth="Expected answer"
)
manager.add_test_case(test_case)
```

### 2. EvaluationMetrics
Calculate various similarity and accuracy metrics.

```python
from benchmark_validation import EvaluationMetrics

metrics = EvaluationMetrics()

# Calculate metrics
similarity = metrics.similarity_score(response, ground_truth)
overlap = metrics.word_overlap_ratio(response, ground_truth)
semantic = metrics.calculate_semantic_score(response, ground_truth)
```

### 3. ModelEvaluator
Evaluate model responses against ground truth.

```python
from benchmark_validation import ModelEvaluator

evaluator = ModelEvaluator(passing_threshold=0.75)
result = evaluator.evaluate(test_case, model_response)

print(f"Passed: {result.passed}")
print(f"Semantic Score: {result.semantic_score}")
```

### 4. ComparisonReporter
Generate comprehensive comparison reports.

```python
from benchmark_validation import ComparisonReporter

reporter = ComparisonReporter()
reporter.add_results("ChatGPT-4", chatgpt_results)
reporter.add_results("Claude-3", claude_results)

reporter.print_comparison()
reporter.export_to_json("report.json")
reporter.export_to_csv("results.csv")
```

## 📈 Evaluation Metrics

| Metric | Description | Range |
|--------|-------------|-------|
| **Exact Match** | Binary check if response exactly matches ground truth | True/False |
| **Similarity Score** | Sequence-based similarity (SequenceMatcher) | 0.0 - 1.0 |
| **Word Overlap** | Ratio of overlapping words | 0.0 - 1.0 |
| **Length Ratio** | Response length / ground truth length | 0.0 - ∞ |
| **Semantic Score** | Composite score weighing multiple factors | 0.0 - 1.0 |

### Semantic Score Calculation
```
semantic_score = (similarity * 0.4) + (word_overlap * 0.4) + (length_penalty * 0.2)
```

## 📊 Sample Output

```
================================================================================
MODEL COMPARISON SUMMARY
================================================================================

ChatGPT-4:
  Tests: 10 | Passed: 8 | Failed: 2
  Pass Rate: 80.0%
  Avg Semantic Score: 0.8456
  Avg Similarity: 0.7892
  Avg Latency: 1234.56 ms
  Exact Matches: 5

Claude-3-Opus:
  Tests: 10 | Passed: 9 | Failed: 1
  Pass Rate: 90.0%
  Avg Semantic Score: 0.8923
  Avg Similarity: 0.8345
  Avg Latency: 987.65 ms
  Exact Matches: 6

================================================================================
CATEGORY BREAKDOWN
================================================================================

FACTUAL:
  ChatGPT-4: 100.0% pass rate, 0.9234 avg semantic
  Claude-3-Opus: 100.0% pass rate, 0.9456 avg semantic

REASONING:
  ChatGPT-4: 75.0% pass rate, 0.7891 avg semantic
  Claude-3-Opus: 87.5% pass rate, 0.8567 avg semantic
```

## 🎨 Customization

### Add Custom API Client
```python
from benchmark_validation import ModelResponse
import time

class CustomAPIClient:
    def __init__(self, model_name: str, api_key: str):
        self.model_name = model_name
        # Initialize your client
    
    def generate_response(self, prompt: str, context: str = ""):
        start = time.time()
        # Your API call here
        response_text = "..."
        
        return ModelResponse(
            model_name=self.model_name,
            response=response_text,
            latency_ms=(time.time() - start) * 1000,
            tokens_used=100
        )
```

### Adjust Evaluation Criteria
```python
# Modify passing threshold
evaluator = ModelEvaluator(passing_threshold=0.85)

# Customize semantic scoring weights
def custom_semantic_score(response, ground_truth):
    sim = metrics.similarity_score(response, ground_truth)
    overlap = metrics.word_overlap_ratio(response, ground_truth)
    # Your custom logic
    return custom_score
```

## 🧪 Advanced Usage

### Programmatic API
```python
from benchmark_validation import run_benchmark
from api_integration import UnifiedAPIClient
import os

# Initialize clients
chatgpt = UnifiedAPIClient("ChatGPT-4", os.getenv("OPENAI_API_KEY"), "gpt-4")
claude = UnifiedAPIClient("Claude-3", os.getenv("ANTHROPIC_API_KEY"), "claude-3-opus-20240229")

# Run benchmark
run_benchmark(
    dataset_path="my_dataset.json",
    models=[
        ("ChatGPT-4", chatgpt),
        ("Claude-3-Opus", claude)
    ],
    output_dir="./results",
    passing_threshold=0.75
)
```

### Batch Testing
```python
import glob

# Test all datasets in a directory
for dataset in glob.glob("datasets/*.json"):
    print(f"Testing {dataset}...")
    run_benchmark(
        dataset_path=dataset,
        models=models,
        output_dir=f"./results/{os.path.basename(dataset)}"
    )
```

## 🐛 Troubleshooting

### API Key Issues
```bash
# Verify API keys are set
echo $OPENAI_API_KEY
echo $ANTHROPIC_API_KEY

# Test API connection
python -c "from api_integration import create_api_clients_from_env; create_api_clients_from_env()"
```

### Import Errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --upgrade

# Check Python version (requires 3.8+)
python --version
```

### Rate Limiting
- Add delays between API calls
- Use exponential backoff
- Implement request queuing

## 📝 Creating Your Own Dataset

1. **Define categories** (e.g., factual, reasoning, coding, summarization)
2. **Write clear prompts** with unambiguous intent
3. **Provide precise ground truth** answers
4. **Add context** when needed for disambiguation
5. **Include metadata** for analysis (difficulty, domain, etc.)

### Example Template
```json
{
  "id": "unique_id",
  "category": "category_name",
  "prompt": "Clear, specific question or instruction",
  "ground_truth": "Precise expected answer",
  "context": "Additional context if needed",
  "metadata": {
    "difficulty": "easy|medium|hard",
    "domain": "field of knowledge",
    "tags": ["tag1", "tag2"]
  }
}
```

## 🤝 Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

MIT License - feel free to use in your projects!

## 🙏 Acknowledgments

- OpenAI API for ChatGPT integration
- Anthropic API for Claude integration
- Python community for excellent libraries

## 📞 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Email: your.email@example.com

---

**Happy Benchmarking! 🚀**
'''

with open('README.md', 'w', encoding='utf-8') as f:
    f.write(readme)

print("✓ Created: README.md")
