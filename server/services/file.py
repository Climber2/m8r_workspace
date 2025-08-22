"""文件管理服务。"""

from pathlib import Path
from typing import List, Optional

from fastapi import HTTPException

from ..schemas import FileInfo, FilesResponse


class FileService:
    """文件管理服务"""
    
    @staticmethod
    def list_files(directory: str = ".", pattern: Optional[str] = None) -> FilesResponse:
        """列出指定目录下的文件"""
        try:
            dir_path = Path(directory)
            if not dir_path.exists():
                raise HTTPException(
                    status_code=404, 
                    detail=f"目录不存在: {directory}"
                )
            
            if not dir_path.is_dir():
                raise HTTPException(
                    status_code=400, 
                    detail=f"路径不是目录: {directory}"
                )
            
            # 获取文件列表
            if pattern:
                files = list(dir_path.glob(pattern))
            else:
                files = list(dir_path.iterdir())
            
            # 构建文件信息列表
            file_info_list = []
            for file_path in sorted(files):
                if file_path.is_file():
                    file_info_list.append(FileInfo(
                        name=file_path.name,
                        path=str(file_path),
                        size=file_path.stat().st_size,
                        type="file"
                    ))
                elif file_path.is_dir():
                    file_info_list.append(FileInfo(
                        name=file_path.name,
                        path=str(file_path),
                        size=None,
                        type="directory"
                    ))
            
            return FilesResponse(
                status="success",
                directory=str(dir_path.absolute()),
                pattern=pattern,
                files=file_info_list,
                total_count=len(file_info_list)
            )
        
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"列出文件时出错: {str(e)}"
            ) 