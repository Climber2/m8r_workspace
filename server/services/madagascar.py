"""马达加斯加工具执行服务。"""

import subprocess
import time
import os
from typing import Dict, List, Any, Optional

from fastapi import HTTPException

from ..config import settings
from ..schemas import ToolRequest, ToolResponse


class MadagascarService:
    """马达加斯加工具执行服务"""
    
    @staticmethod
    def validate_tool_name(tool_name: str) -> None:
        """验证工具名称"""
        if not tool_name.startswith(settings.ALLOWED_COMMAND_PREFIX):
            raise HTTPException(
                status_code=400,
                detail=f"安全限制：只允许执行{settings.ALLOWED_COMMAND_PREFIX}*开头的马达加斯加工具"
            )
    
    @staticmethod
    def build_command(tool_name: str, parameters: Dict[str, Any]) -> List[str]:
        """构建命令参数列表"""
        cmd = [tool_name]
        
        # 添加参数
        for key, value in parameters.items():
            cmd.append(f"{key}={value}")
        
        return cmd
    
    @staticmethod
    def build_command_string(cmd: List[str], input_file: Optional[str] = None, output_file: Optional[str] = None) -> str:
        """构建完整的命令字符串"""
        cmd_str = " ".join(cmd)
        
        # 添加输入输出重定向
        if input_file:
            cmd_str += f" < {input_file}"
        if output_file:
            cmd_str += f" > {output_file}"
        
        return cmd_str
    
    @staticmethod
    def execute_command(cmd_str: str) -> ToolResponse:
        """执行命令并返回结果"""
        start_time = time.time()
        
        print(f"执行命令: {cmd_str}")
        
        try:
            result = subprocess.run(
                cmd_str,
                shell=True,
                capture_output=True,
                text=True,
                timeout=settings.COMMAND_TIMEOUT,
                cwd=settings.WORKING_DIRECTORY
            )
            
            execution_time = time.time() - start_time
            
            return ToolResponse(
                status="success" if result.returncode == 0 else "error",
                stdout=result.stdout,
                stderr=result.stderr,
                returncode=result.returncode,
                command_executed=cmd_str,
                execution_time=execution_time,
                error=None
            )
            
        except subprocess.TimeoutExpired:
            raise HTTPException(
                status_code=408,
                detail=f"命令执行超时（超过{settings.COMMAND_TIMEOUT}秒）"
            )
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"命令执行异常: {str(e)}"
            )
    
    def execute_tool(self, request: ToolRequest) -> ToolResponse:
        """执行单个工具"""
        # 验证工具名称
        self.validate_tool_name(request.tool_name)
        
        # 构建命令
        cmd = self.build_command(request.tool_name, request.parameters)
        cmd_str = self.build_command_string(cmd, request.input_file, request.output_file)
        
        # 执行命令
        return self.execute_command(cmd_str)
    
    @staticmethod
    def get_available_tools() -> Dict[str, Any]:
        """获取可用工具列表（基于RSFROOT/bin目录）"""
        try:
            rsfroot = os.environ.get("RSFROOT")
            if not rsfroot:
                return {
                    "status": "error",
                    "available_tools": [],
                    "note": "环境变量RSFROOT未设置，无法定位马达加斯加工具目录",
                    "error": "RSFROOT not set"
                }
            bin_dir = os.path.join(rsfroot, "bin")
            if not os.path.isdir(bin_dir):
                return {
                    "status": "error",
                    "available_tools": [],
                    "note": f"目录不存在: {bin_dir}",
                    "error": "RSFROOT/bin not found"
                }
            tools = [
                f for f in os.listdir(bin_dir)
                if f.startswith("sf") and os.access(os.path.join(bin_dir, f), os.X_OK)
            ]
            tools.sort()
            return {
                "status": "success",
                "available_tools": tools,
                "note": f"共发现{len(tools)}个sf*工具"
            }
        except Exception as e:
            return {
                "status": "error",
                "available_tools": [],
                "note": "读取RSFROOT/bin目录时出错",
                "error": str(e)
            }