"""马达加斯加工具API项目启动入口。"""

from loguru import logger
import uvicorn
from pathlib import Path
from server.config import settings
import os

os.environ["DATAPATH"] = "/workspace/binary/"

def main():
    """主入口函数"""
    logger.info(f"启动马达加斯加工具API服务器...")
    logger.info(f"工作目录: {Path.cwd()}")
    logger.info(f"服务地址: http://{settings.HOST}:{settings.PORT}")
    logger.info(f"API文档: http://{settings.HOST}:{settings.PORT}/docs")
    
    try:
        uvicorn.run(
            "server.app:app",
            host=settings.HOST,
            port=settings.PORT,
            reload=settings.RELOAD
        )
    except Exception as e:
        logger.error(f"\n❌ 服务异常退出: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main() 