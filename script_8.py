
# Create advanced semantic similarity module (optional enhancement)
semantic_module = '''"""
Advanced Semantic Similarity Module (Optional)
Requires: pip install sentence-transformers
"""

try:
    from sentence_transformers import SentenceTransformer
    import numpy as np
    from scipy.spatial.distance import cosine
    
    SENTENCE_TRANSFORMERS_AVAILABLE = True
except ImportError:
    SENTENCE_TRANSFORMERS_AVAILABLE = False


class AdvancedSemanticScorer:
    """
    Advanced semantic similarity using sentence transformers
    Falls back to basic scoring if dependencies not available
    """
    
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        self.model = None
        self.model_name = model_name
        
        if SENTENCE_TRANSFORMERS_AVAILABLE:
            try:
                print(f"Loading semantic model: {model_name}...")
                self.model = SentenceTransformer(model_name)
                print("✓ Semantic model loaded")
            except Exception as e:
                print(f"✗ Failed to load semantic model: {e}")
                self.model = None
        else:
            print("⚠ sentence-transformers not installed. Using basic scoring.")
            print("  Install with: pip install sentence-transformers")
    
    def calculate_similarity(self, text1: str, text2: str) -> float:
        """
        Calculate semantic similarity between two texts
        
        Returns:
            float: Similarity score between 0.0 and 1.0
        """
        if self.model is None:
            # Fall back to basic scoring
            from benchmark_validation import EvaluationMetrics
            return EvaluationMetrics.calculate_semantic_score(text1, text2)
        
        # Encode texts to embeddings
        embeddings = self.model.encode([text1, text2])
        
        # Calculate cosine similarity
        similarity = 1 - cosine(embeddings[0], embeddings[1])
        
        # Normalize to 0-1 range
        return max(0.0, min(1.0, similarity))
    
    def batch_similarity(self, responses: list, ground_truths: list) -> list:
        """Calculate similarities for multiple pairs efficiently"""
        if self.model is None:
            # Fall back to basic scoring
            from benchmark_validation import EvaluationMetrics
            return [
                EvaluationMetrics.calculate_semantic_score(r, g)
                for r, g in zip(responses, ground_truths)
            ]
        
        # Encode all texts at once (more efficient)
        all_texts = responses + ground_truths
        embeddings = self.model.encode(all_texts)
        
        # Split embeddings
        n = len(responses)
        response_embeddings = embeddings[:n]
        truth_embeddings = embeddings[n:]
        
        # Calculate similarities
        similarities = []
        for resp_emb, truth_emb in zip(response_embeddings, truth_embeddings):
            sim = 1 - cosine(resp_emb, truth_emb)
            similarities.append(max(0.0, min(1.0, sim)))
        
        return similarities


# Integration with main benchmark system
def integrate_advanced_semantic_scoring():
    """
    Integrate advanced semantic scoring into the evaluation system
    Call this at the start of your benchmark script
    """
    if not SENTENCE_TRANSFORMERS_AVAILABLE:
        print("⚠ Advanced semantic scoring not available")
        return None
    
    scorer = AdvancedSemanticScorer()
    
    # Monkey-patch the EvaluationMetrics class
    from benchmark_validation import EvaluationMetrics
    
    def enhanced_semantic_score(response: str, ground_truth: str) -> float:
        return scorer.calculate_similarity(response, ground_truth)
    
    EvaluationMetrics.calculate_semantic_score = staticmethod(enhanced_semantic_score)
    
    print("✓ Advanced semantic scoring integrated")
    return scorer


if __name__ == "__main__":
    # Test semantic similarity
    scorer = AdvancedSemanticScorer()
    
    text1 = "The cat sat on the mat"
    text2 = "A feline was resting on the rug"
    text3 = "The weather is nice today"
    
    print(f"\\nSemantic Similarity Tests:")
    print(f"Similar sentences: {scorer.calculate_similarity(text1, text2):.4f}")
    print(f"Different sentences: {scorer.calculate_similarity(text1, text3):.4f}")
    print(f"Identical sentences: {scorer.calculate_similarity(text1, text1):.4f}")
'''

with open('advanced_semantic.py', 'w', encoding='utf-8') as f:
    f.write(semantic_module)

print("✓ Created: advanced_semantic.py")
