"""文件相关API路由。"""

from typing import Optional

from fastapi import APIRouter, Depends

from ..schemas import FilesResponse
from ..services.file import FileService


router = APIRouter(tags=["files"])


def get_file_service() -> FileService:
    """获取文件服务实例"""
    return FileService()


@router.get("/files", response_model=FilesResponse)
async def list_files(
    directory: str = ".",
    pattern: Optional[str] = None,
    service: FileService = Depends(get_file_service)
):
    """列出指定目录下的文件"""
    return service.list_files(directory, pattern) 