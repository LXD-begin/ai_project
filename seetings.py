import os

# 获取当前文件所在目录（即项目根目录）
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 各子目录路径
DATA_DIR = os.path.join(BASE_DIR, "data")
COMMON_DIR = os.path.join(BASE_DIR, "common")
TEST_CASE_DIR = os.path.join(BASE_DIR, "test_case")
TOOLS_DIR = os.path.join(BASE_DIR, "tools")
OUTPUTS_DIR = os.path.join(BASE_DIR, "outputs")
LOG_DIR = os.path.join(OUTPUTS_DIR, "logs")

api_url_config = "http://127.0.0.1:8001/"

db_config = {"host":"106.12.68.232",
             "port":3306,
             "db_name":"baoxian",
             "user":"root",
             "pwd":"123456"}



