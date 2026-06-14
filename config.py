"""配置文件"""
import json
from pydantic_settings import BaseSettings
from typing import Optional, Set
import os


def parse_extensions(value):
    """解析文件扩展名配置"""
    if isinstance(value, set):
        return value
    if isinstance(value, str):
        return set(ext.strip() for ext in value.split(",") if ext.strip())
    return {"jpg", "jpeg", "png", "gif", "webp", "pdf", "zip", "mp4", "mov"}


class Settings(BaseSettings):
    """应用配置"""

    # 应用基础配置
    APP_NAME: str = "AI 作品集面试助手"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True

    # 数据库配置
    DATABASE_URL: str = "sqlite:///./data/interview_assistant.db"

    # JWT 配置
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 天

    # MiniMax API 配置
    MINIMAX_API_URL: str = "https://api.minimax.chat/v1/text/chatcompletion_v2"
    MINIMAX_API_KEY: Optional[str] = None
    MINIMAX_MODEL: str = "MiniMax-Text-01"

    # 文件上传配置
    UPLOAD_DIR: str = "./uploads"
    MAX_FILE_SIZE: int = 50 * 1024 * 1024  # 50MB
    ALLOWED_EXTENSIONS: str = "jpg,jpeg,png,gif,webp,pdf,zip,mp4,mov"

    # CORS 配置
    CORS_ORIGINS: str = "http://localhost:3000,http://localhost:8080"

    class Config:
        env_file = ".env"
        case_sensitive = True

    @property
    def allowed_extensions_set(self) -> Set[str]:
        return parse_extensions(self.ALLOWED_EXTENSIONS)

    @property
    def cors_origins_list(self) -> list:
        if isinstance(self.CORS_ORIGINS, list):
            return self.CORS_ORIGINS
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",") if origin.strip()]


settings = Settings()

# 确保上传目录存在
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
os.makedirs("./data", exist_ok=True)