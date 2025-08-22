"""马达加斯加工具API服务器包。"""

from .app import create_app
from .config import settings

__version__ = "1.0.0"

__all__ = [
    "create_app",
    "settings"
] 