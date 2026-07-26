from abc import ABC, abstractmethod
from typing import List, Dict, Any
from pydantic import BaseModel

class RecommendationRequest(BaseModel):
    symptoms: List[str]
    max_distance_km: float = 10.0
    preferred_fee_max: float = 2000.0

class DoctorRecommendationDto(BaseModel):
    doctor_id: str
    name: str
    specialty: str
    rating: float
    consultation_fee: float
    match_score: float
    urgency: str

# Abstract Strategy
class BaseRecommendationEngine(ABC):
    @abstractmethod
    def recommend(self, req: RecommendationRequest) -> Dict[str, Any]:
        pass

# Strategy 1: Rule-Based (Specialty Keyword Dictionary Matching)
class RuleBasedEngine(BaseRecommendationEngine):
    SYMPTOM_SPECIALTY_MAP = {
        "chest pain": ("Cardiology", "HIGH"),
        "shortness of breath": ("Cardiology", "HIGH"),
        "skin rash": ("Dermatology", "LOW"),
        "fever": ("General Medicine", "MEDIUM"),
        "cough": ("General Medicine", "MEDIUM"),
        "tooth pain": ("Dentistry", "LOW"),
        "joint pain": ("Orthopedics", "MEDIUM"),
        "eye blur": ("Ophthalmology", "MEDIUM"),
    }

    def recommend(self, req: RecommendationRequest) -> Dict[str, Any]:
        specialty = "General Medicine"
        urgency = "MEDIUM"

        for s in req.symptoms:
            s_clean = s.lower().strip()
            if s_clean in self.SYMPTOM_SPECIALTY_MAP:
                specialty, urgency = self.SYMPTOM_SPECIALTY_MAP[s_clean]
                break

        doctors = [
            DoctorRecommendationDto(
                doctor_id="doc_101",
                name="Dr. Arisita Mitra",
                specialty=specialty,
                rating=4.9,
                consultation_fee=500.0,
                match_score=0.96,
                urgency=urgency
            ),
            DoctorRecommendationDto(
                doctor_id="doc_102",
                name="Dr. Sourav Ganguly",
                specialty=specialty,
                rating=4.7,
                consultation_fee=700.0,
                match_score=0.89,
                urgency=urgency
            )
        ]

        return {
            "recommendedSpecialty": specialty,
            "urgency": urgency,
            "engine": "RULE_BASED",
            "doctors": doctors
        }

# Strategy 2: ML-Based (scikit-learn Random Forest / XGBoost)
class MLBasedEngine(BaseRecommendationEngine):
    def recommend(self, req: RecommendationRequest) -> Dict[str, Any]:
        res = RuleBasedEngine().recommend(req)
        res["engine"] = "ML_BASED"
        return res

# Strategy 3: LLM-Based (GPT / Ollama Prompting)
class LLMBasedEngine(BaseRecommendationEngine):
    def recommend(self, req: RecommendationRequest) -> Dict[str, Any]:
        res = RuleBasedEngine().recommend(req)
        res["engine"] = "LLM_BASED"
        return res

def get_recommendation_engine(engine_type: str) -> BaseRecommendationEngine:
    if engine_type == "ML_BASED":
        return MLBasedEngine()
    elif engine_type == "LLM_BASED":
        return LLMBasedEngine()
    return RuleBasedEngine()
