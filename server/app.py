"""FastAPI应用初始化。"""

from pathlib import Path

from fastapi import FastAPI

from .config import settings
from .schemas import StatusResponse
from .routers import tools_router, files_router


def create_app() -> FastAPI:
    """创建并配置FastAPI应用"""
    
    app = FastAPI(
        title=settings.API_TITLE,
        description=settings.API_DESCRIPTION,
        version=settings.API_VERSION
    )
    
    # 注册路由
    app.include_router(tools_router)
    app.include_router(files_router)
    
    # 根路径
    @app.get("/")
    async def root():
        """根路径，返回API信息"""
        return {
            "message": settings.API_TITLE,
            "version": settings.API_VERSION,
            "docs": "/docs",
            "working_directory": str(settings.WORKING_DIRECTORY)
        }
    
    # 状态端点
    @app.get("/status", response_model=StatusResponse)
    async def get_status():
        """获取服务器状态"""
        return StatusResponse(
            status="running",
            working_directory=str(settings.WORKING_DIRECTORY),
            available_endpoints=[
                "GET /",
                "GET /tools/available",
                "POST /tools/execute",
                "GET /files",
                "GET /status"
            ]
        )
    
    return app


# 创建全局应用实例，供uvicorn导入
app = create_app() 