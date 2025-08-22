"""工具相关API路由。"""

from fastapi import APIRouter, Depends

from ..schemas import ToolRequest, ToolResponse, AvailableToolsResponse
from ..services.madagascar import MadagascarService


router = APIRouter(prefix="/tools", tags=["tools"])


def get_madagascar_service() -> MadagascarService:
    """获取马达加斯加服务实例"""
    return MadagascarService()


@router.get("/available", response_model=AvailableToolsResponse)
async def list_available_tools():
    """列出可用的马达加斯加工具"""
    return MadagascarService.get_available_tools()


@router.post("/execute", response_model=ToolResponse)
async def execute_tool(
    request: ToolRequest,
    service: MadagascarService = Depends(get_madagascar_service)
):
    """执行单个马达加斯加工具"""
    return service.execute_tool(request) 