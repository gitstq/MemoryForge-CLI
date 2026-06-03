"""
Semantic Search Engine - Keyword-based relevance scoring with TF-IDF-like ranking.
Provides intelligent search without external NLP dependencies.
"""

import math
import re
import time
from collections import Counter
from typing import List, Dict, Any, Optional


class SemanticSearchEngine:
    """Lightweight semantic search using TF-IDF-like scoring."""

    def __init__(self):
        self._stop_words = {
            "a", "an", "the", "is", "are", "was", "were", "be", "been", "being",
            "have", "has", "had", "do", "does", "did", "will", "would", "could",
            "should", "may", "might", "shall", "can", "need", "dare", "ought",
            "used", "to", "of", "in", "for", "on", "with", "at", "by", "from",
            "as", "into", "through", "during", "before", "after", "above", "below",
            "between", "out", "off", "over", "under", "again", "further", "then",
            "once", "here", "there", "when", "where", "why", "how", "all", "both",
            "each", "few", "more", "most", "other", "some", "such", "no", "nor",
            "not", "only", "own", "same", "so", "than", "too", "very", "just",
            "because", "but", "and", "or", "if", "while", "about", "up", "it",
            "its", "this", "that", "these", "those", "i", "me", "my", "we",
            "our", "you", "your", "he", "him", "his", "she", "her", "they",
            "them", "their", "what", "which", "who", "whom",
        }

    def _tokenize(self, text: str) -> List[str]:
        """Tokenize text into lowercase words, removing stop words."""
        words = re.findall(r'\b[a-zA-Z0-9\u4e00-\u9fff]+\b', text.lower())
        return [w for w in words if w not in self._stop_words and len(w) > 1]

    def _compute_tf(self, tokens: List[str]) -> Dict[str, float]:
        """Compute term frequency."""
        if not tokens:
            return {}
        count = Counter(tokens)
        total = len(tokens)
        return {word: freq / total for word, freq in count.items()}

    def _compute_similarity(self, query_tokens: List[str], doc_tokens: List[str]) -> float:
        """Compute cosine similarity between query and document token vectors."""
        if not query_tokens or not doc_tokens:
            return 0.0

        query_tf = self._compute_tf(query_tokens)
        doc_tf = self._compute_tf(doc_tokens)

        all_terms = set(query_tf.keys()) | set(doc_tf.keys())
        query_vec = [query_tf.get(t, 0.0) for t in all_terms]
        doc_vec = [doc_tf.get(t, 0.0) for t in all_terms]

        dot_product = sum(q * d for q, d in zip(query_vec, doc_vec))
        norm_q = math.sqrt(sum(q ** 2 for q in query_vec))
        norm_d = math.sqrt(sum(d ** 2 for d in doc_vec))

        if norm_q == 0 or norm_d == 0:
            return 0.0
        return dot_product / (norm_q * norm_d)

    def _exact_match_boost(self, query: str, content: str) -> float:
        """Boost score for exact phrase matches."""
        query_lower = query.lower()
        content_lower = content.lower()
        boost = 0.0

        if query_lower in content_lower:
            boost += 0.5

        query_words = query_lower.split()
        if len(query_words) > 1:
            consecutive_matches = 0
            for i in range(len(content_lower) - len(query_lower)):
                if content_lower[i:i + len(query_lower)] == query_lower:
                    consecutive_matches += 1
            boost += min(consecutive_matches * 0.2, 0.5)

        return boost

    def search(
        self,
        query: str,
        memories: List[Dict[str, Any]],
        limit: int = 20,
        min_score: float = 0.05,
    ) -> List[Dict[str, Any]]:
        """
        Search memories using semantic similarity scoring.

        Args:
            query: Search query string
            memories: List of memory dictionaries
            limit: Maximum results to return
            min_score: Minimum similarity score threshold

        Returns:
            List of memories sorted by relevance score, with '_score' field added
        """
        if not query or not memories:
            return []

        query_tokens = self._tokenize(query)
        if not query_tokens:
            return []

        scored = []
        for memory in memories:
            content = memory.get("content", "")
            key = memory.get("key", "")
            category = memory.get("category", "")
            tags = " ".join(memory.get("tags", []))

            combined_text = f"{key} {content} {category} {tags}"
            doc_tokens = self._tokenize(combined_text)

            similarity = self._compute_similarity(query_tokens, doc_tokens)
            exact_boost = self._exact_match_boost(query, combined_text)

            importance_boost = memory.get("importance", 0.5) * 0.2
            recency_boost = 0.0
            updated_at = memory.get("updated_at", 0)
            age_days = (time.time() - updated_at) / 86400
            if age_days < 1:
                recency_boost = 0.15
            elif age_days < 7:
                recency_boost = 0.08
            elif age_days < 30:
                recency_boost = 0.03

            access_boost = min(memory.get("access_count", 0) * 0.01, 0.1)

            total_score = similarity + exact_boost + importance_boost + recency_boost + access_boost

            if total_score >= min_score:
                result = dict(memory)
                result["_score"] = round(total_score, 4)
                scored.append(result)

        scored.sort(key=lambda x: x["_score"], reverse=True)
        return scored[:limit]
