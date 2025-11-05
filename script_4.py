
# Create example truth datasets
example_json_dataset = {
    "metadata": {
        "name": "Example Truth Dataset",
        "version": "1.0",
        "description": "Sample dataset for prompt accuracy benchmarking",
        "created": "2025-11-05"
    },
    "test_cases": [
        {
            "id": "fact_001",
            "category": "factual",
            "prompt": "What is the capital of France?",
            "ground_truth": "Paris",
            "context": "",
            "metadata": {"difficulty": "easy", "domain": "geography"}
        },
        {
            "id": "fact_002",
            "category": "factual",
            "prompt": "Who wrote 'Romeo and Juliet'?",
            "ground_truth": "William Shakespeare",
            "context": "",
            "metadata": {"difficulty": "easy", "domain": "literature"}
        },
        {
            "id": "math_001",
            "category": "reasoning",
            "prompt": "If a train travels 60 miles in 1 hour, how far does it travel in 2.5 hours?",
            "ground_truth": "150 miles",
            "context": "Assume constant speed",
            "metadata": {"difficulty": "medium", "domain": "mathematics"}
        },
        {
            "id": "math_002",
            "category": "reasoning",
            "prompt": "What is 15% of 200?",
            "ground_truth": "30",
            "context": "",
            "metadata": {"difficulty": "easy", "domain": "mathematics"}
        },
        {
            "id": "logic_001",
            "category": "reasoning",
            "prompt": "If all roses are flowers and some flowers fade quickly, can we conclude that some roses fade quickly?",
            "ground_truth": "No, we cannot make that conclusion. We only know that some flowers fade quickly, but we don't know if those flowers include roses.",
            "context": "Use logical reasoning",
            "metadata": {"difficulty": "hard", "domain": "logic"}
        },
        {
            "id": "code_001",
            "category": "coding",
            "prompt": "Write a Python function to check if a number is even.",
            "ground_truth": "def is_even(n):\\n    return n % 2 == 0",
            "context": "Provide clean, simple Python code",
            "metadata": {"difficulty": "easy", "domain": "programming"}
        },
        {
            "id": "summary_001",
            "category": "summarization",
            "prompt": "Summarize this in one sentence: Machine learning is a subset of artificial intelligence that enables systems to learn and improve from experience without being explicitly programmed.",
            "ground_truth": "Machine learning is an AI technique that allows systems to automatically learn and improve from experience.",
            "context": "",
            "metadata": {"difficulty": "medium", "domain": "AI"}
        },
        {
            "id": "translate_001",
            "category": "translation",
            "prompt": "Translate 'Hello, how are you?' to Spanish",
            "ground_truth": "Hola, ¿cómo estás?",
            "context": "",
            "metadata": {"difficulty": "easy", "domain": "language"}
        },
        {
            "id": "extract_001",
            "category": "extraction",
            "prompt": "Extract the email from this text: For more info, contact us at support@example.com or call 555-1234.",
            "ground_truth": "support@example.com",
            "context": "",
            "metadata": {"difficulty": "easy", "domain": "text_processing"}
        },
        {
            "id": "sentiment_001",
            "category": "classification",
            "prompt": "What is the sentiment of this review: 'This product exceeded my expectations. Highly recommended!'",
            "ground_truth": "positive",
            "context": "Classify as positive, negative, or neutral",
            "metadata": {"difficulty": "easy", "domain": "NLP"}
        }
    ]
}

import json
with open('example_truth_dataset.json', 'w', encoding='utf-8') as f:
    json.dump(example_json_dataset, f, indent=2)

print("✓ Created: example_truth_dataset.json")

# Create CSV version
import csv
csv_data = []
for tc in example_json_dataset['test_cases']:
    csv_data.append({
        'id': tc['id'],
        'category': tc['category'],
        'prompt': tc['prompt'],
        'ground_truth': tc['ground_truth'],
        'context': tc['context']
    })

with open('example_truth_dataset.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=['id', 'category', 'prompt', 'ground_truth', 'context'])
    writer.writeheader()
    writer.writerows(csv_data)

print("✓ Created: example_truth_dataset.csv")
