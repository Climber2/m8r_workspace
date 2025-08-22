"""API数据模型定义。"""

from typing import Dict, List, Optional, Any
from pydantic import BaseModel, Field


class ToolRequest(BaseModel):
    """工具调用请求模型"""
    tool_name: str = Field(..., title="工具名称，必须以sf开头", examples=["sfspike"])
    parameters: Dict[str, Any] = Field(default_factory=dict, title="参数字典", examples=[{"n1": 100, "d1": 0.004}])
    input_file: Optional[str] = Field(None, title="输入文件路径", examples=["input.rsf"])
    output_file: Optional[str] = Field(None, title="输出文件路径", examples=["output.rsf"])


class ToolResponse(BaseModel):
    """工具调用响应模型"""
    status: str = Field(..., description="执行状态：success或error")
    stdout: Optional[str] = Field(None, description="标准输出")
    stderr: Optional[str] = Field(None, description="标准错误输出") 
    returncode: Optional[int] = Field(None, description="返回代码")
    command_executed: str = Field(..., description="实际执行的命令")
    execution_time: Optional[float] = Field(None, description="执行时间（秒）")
    error: Optional[str] = Field(None, description="错误信息")


class FileInfo(BaseModel):
    """文件信息模型"""
    name: str = Field(..., description="文件名")
    path: str = Field(..., description="文件路径")
    size: Optional[int] = Field(None, description="文件大小（字节）")
    type: str = Field(..., description="类型：file或directory")


class FilesResponse(BaseModel):
    """文件列表响应模型"""
    status: str = Field(..., description="状态")
    directory: str = Field(..., description="目录路径")
    pattern: Optional[str] = Field(None, description="匹配模式")
    files: List[FileInfo] = Field(..., description="文件列表")
    total_count: int = Field(..., description="文件总数")


class StatusResponse(BaseModel):
    """状态响应模型"""
    status: str = Field(..., description="服务器状态")
    working_directory: str = Field(..., description="工作目录")
    available_endpoints: List[str] = Field(..., description="可用端点列表")


class AvailableToolsResponse(BaseModel):
    """可用工具响应模型"""
    status: str = Field(..., description="状态")
    available_tools: List[str] = Field(..., description="可用工具列表")
    note: str = Field(..., description="说明信息")
    error: Optional[str] = Field(None, description="错误信息")