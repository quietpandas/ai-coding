"""
应用配置常量
"""

import os

# 预设分类
CATEGORIES = ["餐饮", "交通", "购物", "娱乐", "居住", "其他"]

# 数据库文件路径（与 config.py 同目录）
DB_PATH = os.path.join(os.path.dirname(__file__), "finance.db")
