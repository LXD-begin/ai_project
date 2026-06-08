import os
import logging
from datetime import datetime
from seetings import LOG_DIR

os.makedirs(LOG_DIR, exist_ok=True)


def init_logger(name):
    """初始化 logger，同时输出到控制台和日志文件"""
    log_file = os.path.join(LOG_DIR, f"{datetime.now().strftime('%Y%m%d')}.log")

    formatter = logging.Formatter(
        fmt="%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # 控制台输出
    console = logging.StreamHandler()
    console.setFormatter(formatter)

    # 文件输出
    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setFormatter(formatter)

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    logger.addHandler(console)
    logger.addHandler(file_handler)

    return logger


# 供外部直接导入使用
log = init_logger("api")
