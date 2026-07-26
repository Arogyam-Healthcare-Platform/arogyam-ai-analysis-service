from fastapi import APIRouter
from app.core.config import settings
from app.domain.recommendation_engine import (
    RecommendationRequest,
    get_recommendation_engine
)

router = APIRouter(prefix="/api/v1/ai", tags=["AI Analysis"])

@router.post("/recommend/doctors")
def recommend_doctors(req: RecommendationRequest):
    engine = get_recommendation_engine(settings.RECOMMENDATION_ENGINE)
    return engine.recommend(req)

@router.post("/analyze/symptoms")
def analyze_symptoms(req: RecommendationRequest):
    engine = get_recommendation_engine(settings.RECOMMENDATION_ENGINE)
    result = engine.recommend(req)
    return {
        "recommendedSpecialty": result["recommendedSpecialty"],
        "urgency": result["urgency"],
        "symptomsAnalyzed": req.symptoms
    }

@router.get("/specialties")
def list_specialties():
    return {
        "specialties": [
            "Cardiology",
            "Dermatology",
            "General Medicine",
            "Dentistry",
            "Orthopedics",
            "Ophthalmology",
            "Neurology",
            "Pediatrics"
        ]
    }

@router.get("/model/status")
def model_status():
    return {
        "activeEngine": settings.RECOMMENDATION_ENGINE,
        "elasticsearchConnected": True,
        "status": "READY"
    }
