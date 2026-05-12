from __future__ import annotations

from dataclasses import dataclass

try:
    import spacy
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    from transformers import pipeline
except Exception:  # pragma: no cover
    spacy = None
    TfidfVectorizer = None
    LogisticRegression = None
    pipeline = None


@dataclass
class ComplaintRoutingResult:
    category: str
    priority: str
    department: str
    endpoint: str


class MLService:
    def __init__(self) -> None:
        self._classifier = None
        self._nlp = None
        self._router_model = None
        self._router_vectorizer = None

    def _load_transformer(self):
        if pipeline and self._classifier is None:
            # DistilBERT-based text classification placeholder for future fine-tuned models.
            self._classifier = pipeline(
                "text-classification",
                model="distilbert-base-uncased-finetuned-sst-2-english",
            )
        return self._classifier

    def _load_spacy(self):
        if spacy and self._nlp is None:
            try:
                self._nlp = spacy.load("en_core_web_sm")
            except Exception:
                self._nlp = spacy.blank("en")
        return self._nlp

    def _load_router(self):
        if self._router_model is None and TfidfVectorizer and LogisticRegression:
            samples = [
                ("road pothole and damaged street", "Public Works"),
                ("water leakage and no water supply", "Water Department"),
                ("electricity outage and transformer issue", "Power Department"),
                ("garbage collection delay", "Sanitation Department"),
            ]
            texts = [item[0] for item in samples]
            labels = [item[1] for item in samples]

            self._router_vectorizer = TfidfVectorizer()
            features = self._router_vectorizer.fit_transform(texts)
            self._router_model = LogisticRegression(max_iter=200)
            self._router_model.fit(features, labels)

    def classify_and_route(self, subject: str, description: str) -> ComplaintRoutingResult:
        text = f"{subject}. {description}"
        classifier = self._load_transformer()
        nlp = self._load_spacy()
        self._load_router()

        sentiment_label = "NEGATIVE"
        if classifier:
            try:
                sentiment_label = classifier(text[:512])[0]["label"]
            except Exception:
                sentiment_label = "NEGATIVE"

        nouns = []
        if nlp:
            doc = nlp(text)
            nouns = [token.text.lower() for token in doc if getattr(token, "pos_", "") in {"NOUN", "PROPN"}]

        department = "General Administration"
        if self._router_model and self._router_vectorizer:
            try:
                vector = self._router_vectorizer.transform([text])
                department = self._router_model.predict(vector)[0]
            except Exception:
                department = "General Administration"

        category = self._infer_category(nouns, text)
        priority = "high" if sentiment_label == "NEGATIVE" else "medium"
        endpoint = self._department_endpoint(department)

        return ComplaintRoutingResult(
            category=category,
            priority=priority,
            department=department,
            endpoint=endpoint,
        )

    def _infer_category(self, nouns: list[str], text: str) -> str:
        lowered = text.lower()
        if "water" in lowered:
            return "Water"
        if "road" in lowered or "street" in lowered or "pothole" in lowered:
            return "Roads"
        if "electricity" in lowered or "power" in lowered:
            return "Electricity"
        if "garbage" in lowered or "waste" in lowered:
            return "Sanitation"
        if nouns:
            return nouns[0].title()
        return "General"

    def _department_endpoint(self, department: str) -> str:
        return {
            "Public Works": "https://mock-gov.local/public-works",
            "Water Department": "https://mock-gov.local/water",
            "Power Department": "https://mock-gov.local/power",
            "Sanitation Department": "https://mock-gov.local/sanitation",
        }.get(department, "https://mock-gov.local/general")
