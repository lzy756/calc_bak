from flask import Blueprint, render_template

# 创建蓝图
static_bp = Blueprint('static', __name__)

@static_bp.route('/')
def index():
    """计算器主页面"""
    return render_template('index.html')

@static_bp.route('/calculator')
def calculator():
    """计算器页面（别名）"""
    return render_template('index.html')