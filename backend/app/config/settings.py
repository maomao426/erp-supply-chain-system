from typing import List, Optional

from pydantic import model_validator
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """应用配置。

    读取顺序: 环境变量 > backend/.env > 项目根 .env
    本地开发时在 backend/ 目录运行, 会先找 backend/.env 再找 ../.env
    Docker 容器中 .env 放在 /app/.env
    """

    # 应用
    APP_NAME: str = "ERP System"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True

    # 服务
    SERVER_HOST: str = "0.0.0.0"
    SERVER_PORT: int = 8000

    # 数据库连接参数
    DB_HOST: str = "127.0.0.1"
    DB_PORT: int = 3306
    DB_USER: str = "root"
    DB_PASSWORD: str = "Shifukang0426..."
    DB_NAME: str = "erp"
    # 若显式提供完整 URL 则优先使用, 否则由 DB_* 拼接
    DATABASE_URL: Optional[str] = "mysql+pymysql://root:Shifukang0426...@127.0.0.1:3306/erp"

    # Redis (预留)
    REDIS_HOST: str = "127.0.0.1"
    REDIS_PORT: int = 6379
    REDIS_PASSWORD: str = ""
    REDIS_DB: int = 0

    # JWT
    JWT_SECRET_KEY: str = "erp-secret-key"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 1440

    # CORS (逗号分隔的源列表)
    CORS_ORIGINS: str = "http://localhost:5173,http://localhost:3000"

    # LLM
    LLM_API_KEY: str = ""
    LLM_API_URL: str = "https://api.deepseek.com/chat/completions"
    LLM_MODEL: str = "deepseek-chat"

    @model_validator(mode="after")
    def assemble_database_url(self):
        """若未显式提供 DATABASE_URL, 则由 DB_* 字段拼接而成。"""
        if not self.DATABASE_URL:
            self.DATABASE_URL = (
                f"mysql+pymysql://{self.DB_USER}:{self.DB_PASSWORD}"
                f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
            )
        return self

    @property
    def cors_origins_list(self) -> List[str]:
        """CORS_ORIGINS 字符串按逗号切成列表。"""
        return [o.strip() for o in self.CORS_ORIGINS.split(",") if o.strip()]

    class Config:
        # 先读 backend/.env, 再读项目根 .env
        env_file = (".env", "../.env")
        env_file_encoding = "utf-8"
        case_sensitive = True


settings = Settings()
