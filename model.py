import json
import random
import re
from collections import Counter
from pathlib import Path

try:
    from nltk.stem import PorterStemmer
except ImportError:  # Keeps the project runnable before dependencies are installed.
    PorterStemmer = None


class CyberSafetyChatbot:
    """Small NLP engine for intent matching with transparent scoring."""

    def __init__(self, intents_path):
        self.intents_path = Path(intents_path)
        self.intents = self._load_intents()
        self.stemmer = PorterStemmer() if PorterStemmer else None
        self.stop_words = {
            "a",
            "an",
            "and",
            "are",
            "can",
            "do",
            "does",
            "for",
            "how",
            "i",
            "is",
            "it",
            "my",
            "of",
            "on",
            "or",
            "should",
            "the",
            "to",
            "what",
            "when",
            "why",
            "with",
            "you",
        }
        self.intent_vectors = self._build_intent_vectors()

    def _load_intents(self):
        with self.intents_path.open("r", encoding="utf-8") as file:
            payload = json.load(file)
        return payload["intents"]

    def preprocess(self, text):
        tokens = re.findall(r"[a-zA-Z0-9']+", text.lower())
        meaningful = [token for token in tokens if token not in self.stop_words]
        if self.stemmer:
            return [self.stemmer.stem(token) for token in meaningful]
        return meaningful

    def _build_intent_vectors(self):
        vectors = {}
        for intent in self.intents:
            tokens = []
            for pattern in intent["patterns"]:
                tokens.extend(self.preprocess(pattern))
            tokens.extend(self.preprocess(" ".join(intent.get("keywords", []))))
            vectors[intent["tag"]] = Counter(tokens)
        return vectors

    def classify_intent(self, user_message):
        query_tokens = self.preprocess(user_message)
        if not query_tokens:
            return None, 0.0

        query_vector = Counter(query_tokens)
        scores = []

        for intent in self.intents:
            vector = self.intent_vectors[intent["tag"]]
            overlap = sum(min(query_vector[token], vector[token]) for token in query_vector)
            keyword_boost = self._keyword_boost(user_message, intent)
            score = overlap + keyword_boost
            normalized = score / max(len(set(query_tokens)), 1)
            scores.append((intent, normalized))

        best_intent, confidence = max(scores, key=lambda item: item[1])
        if confidence < 0.35:
            return None, confidence
        return best_intent, min(confidence, 1.0)

    def _keyword_boost(self, message, intent):
        text = message.lower()
        boost = 0.0
        for keyword in intent.get("keywords", []):
            if keyword.lower() in text:
                boost += 0.7
        return boost

    def get_response(self, user_message, context=None):
        context = context or {}
        intent, confidence = self.classify_intent(user_message)

        if not intent:
            return {
                "intent": "unknown",
                "confidence": round(confidence, 2),
                "response": (
                    "I am not fully sure about that yet. Try asking about phishing, malware, "
                    "passwords, safe browsing, social engineering, device security, or updates."
                ),
                "tips": [
                    "Avoid sharing passwords or one-time codes.",
                    "Check links before clicking.",
                    "Keep apps and devices updated.",
                ],
                "context": context,
            }

        context["last_intent"] = intent["tag"]
        return {
            "intent": intent["tag"],
            "confidence": round(confidence, 2),
            "response": random.choice(intent["responses"]),
            "tips": intent.get("tips", []),
            "context": context,
        }
