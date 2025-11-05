
# Create a quick start guide
quickstart = '''# Quick Start Guide

Get up and running in 5 minutes!

## Step 1: Installation (2 minutes)

```bash
# Clone the repository
git clone https://github.com/yourusername/prompt-accuracy-benchmark.git
cd prompt-accuracy-benchmark

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\\Scripts\\activate

# Install dependencies
pip install -r requirements.txt
```

## Step 2: Try the Demo (1 minute)

Run the demo to see how it works (no API keys needed):

```bash
python demo.py
```

This will:
- Load the example dataset
- Run mock tests with 3 simulated models
- Generate comparison reports
- Export results to `demo_results/`

## Step 3: Set Up API Keys (1 minute)

```bash
# Linux/Mac
export OPENAI_API_KEY='sk-your-key-here'
export ANTHROPIC_API_KEY='sk-ant-your-key-here'

# Windows
set OPENAI_API_KEY=sk-your-key-here
set ANTHROPIC_API_KEY=sk-ant-your-key-here
```

Or create a `.env` file:
```
OPENAI_API_KEY=sk-your-key-here
ANTHROPIC_API_KEY=sk-ant-your-key-here
```

## Step 4: Run Real Benchmark (1 minute)

```bash
python run_benchmark.py --dataset example_truth_dataset.json
```

Check results in `results/` directory!

## Step 5: Create Your Dataset

Create `my_dataset.json`:

```json
{
  "test_cases": [
    {
      "id": "my_test_1",
      "category": "factual",
      "prompt": "Your question here?",
      "ground_truth": "Expected answer",
      "context": ""
    }
  ]
}
```

Run it:
```bash
python run_benchmark.py --dataset my_dataset.json
```

## Common Commands

```bash
# Run with specific models
python run_benchmark.py --dataset data.json --models chatgpt

# Adjust passing threshold
python run_benchmark.py --dataset data.json --threshold 0.8

# Custom output directory
python run_benchmark.py --dataset data.json --output-dir ./my_results
```

## Troubleshooting

**"No API keys found"**
- Make sure environment variables are set
- Verify with: `echo $OPENAI_API_KEY`

**"Module not found"**
- Activate virtual environment
- Reinstall: `pip install -r requirements.txt`

**"Dataset not found"**
- Check file path
- Use absolute path if needed

## Next Steps

1. Read the full [README.md](README.md)
2. Customize evaluation metrics
3. Add your own test cases
4. Integrate with your CI/CD pipeline

**Happy benchmarking! 🚀**
'''

with open('QUICKSTART.md', 'w', encoding='utf-8') as f:
    f.write(quickstart)

print("✓ Created: QUICKSTART.md")
