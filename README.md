# 🤖 Arogyam AI Analysis & Recommendation Microservice (Python)

The **Arogyam AI Analysis Microservice** provides intelligent, natural-language symptom analysis and doctor recommendations for patients.

---

## 🌟 Key Features

1. **Natural Language Symptom Analyzer**: Parses patient health concerns (e.g. *"chest tightness and difficulty breathing"*) and determines urgency levels (`EMERGENCY`, `HIGH`, `MEDIUM`, `LOW`).
2. **Strategy Pattern Architecture**: Interfaces with a `RecommendationEngine` supporting hot-swappable models (`RuleBasedEngine`, `MLBasedEngine`, `LLMBasedEngine`).
3. **Elasticsearch Integration**: Matches analyzed medical specialties against indexed doctor profiles in sub-millisecond response times.

---

## 📁 Directory Structure (Beginner Explanation)

```
arogyam-ai-analysis-service/
├── app/
│   ├── core/
│   │   └── config.py              # Environment variables & ES settings
│   ├── engine/
│   │   ├── base.py                # Abstract RecommendationEngine interface (OCP)
│   │   ├── rule_based_engine.py   # Medical keyword rule matcher
│   │   └── ml_based_engine.py     # Machine Learning / LLM classifier placeholder
│   └── main.py                    # FastAPI entry point
├── Dockerfile                     # Python container setup
├── requirements.txt               # Dependencies (FastAPI, Elasticsearch, pydantic)
└── README.md                      # Documentation
```

---

## 🚀 How to Run Locally

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run with Uvicorn
uvicorn main:app --port 8014 --reload
```
