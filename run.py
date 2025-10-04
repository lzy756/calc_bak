#!/usr/bin/env python3
"""
科学计算器启动脚本
运行: python run.py
"""

import os
import sys

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

from app.main import app

if __name__ == '__main__':
    print("=" * 50)
    print("科学计算器服务器启动中...")
    print("=" * 50)
    print("项目信息:")
    print(f"- 名称: 科学计算器")
    print(f"- 版本: 1.0.0")
    print(f"- 作者: Flask Calculator Team")
    print("")
    print("服务器配置:")
    print(f"- 地址: http://0.0.0.0:5000")
    print(f"- 模式: {'开发' if app.config['DEBUG'] else '生产'}")
    print("")
    print("可用端点:")
    print(f"- 计算器界面: http://localhost:5000/")
    print(f"- API计算: http://localhost:5000/api/calculate")
    print(f"- 函数列表: http://localhost:5000/api/functions")
    print(f"- 常量列表: http://localhost:5000/api/constants")
    print(f"- 健康检查: http://localhost:5000/api/health")
    print("=" * 50)
    print("")
    
    # 启动Flask应用
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True
    )