"""应用配置管理。"""

import os
from pathlib import Path


class Settings:
    """应用配置类"""
    
    # 服务器配置
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", "9009"))
    RELOAD: bool = os.getenv("RELOAD", "true").lower() == "true"
    
    # API配置
    API_TITLE: str = "Madagascar Tools API"
    API_DESCRIPTION: str = "用于调用马达加斯加地震数据处理工具的REST API"
    API_VERSION: str = "1.0.0"
    
    # 执行配置
    COMMAND_TIMEOUT: int = int(os.getenv("COMMAND_TIMEOUT", "120"))  # 秒
    ALLOWED_COMMAND_PREFIX: str = "sf"
    
    # 工作目录
    WORKING_DIRECTORY: Path = Path.cwd()
    
    # 安全配置
    MAX_FILE_SIZE: int = int(os.getenv("MAX_FILE_SIZE", "1073741824"))  # 1GB


# 全局配置实例
settings = Settings() 