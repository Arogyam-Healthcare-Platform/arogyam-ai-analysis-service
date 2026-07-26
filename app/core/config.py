import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Arogyam AI Analysis Service"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    PORT: int = 8014

    ELASTICSEARCH_URL: str = os.getenv("ELASTICSEARCH_URL", "http://localhost:9200")
    REDIS_HOST: str = os.getenv("REDIS_HOST", "localhost")
    REDIS_PORT: int = int(os.getenv("REDIS_PORT", "6379"))
    REDIS_PASSWORD: str = os.getenv("REDIS_PASSWORD", "redis_secure_pass_2026")
    KAFKA_BROKERS: str = os.getenv("KAFKA_BROKERS", "localhost:29092")
    RECOMMENDATION_ENGINE: str = os.getenv("RECOMMENDATION_ENGINE", "RULE_BASED")
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "mock_key")

settings = Settings()
