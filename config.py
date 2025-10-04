import os

class Config:
    """基础配置类"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    DEBUG = True
    
    # API配置
    API_PREFIX = '/api'
    
    # 计算器配置
    MAX_EXPRESSION_LENGTH = 1000
    MAX_PRECISION = 15
    
    # 支持的函数列表
    SUPPORTED_FUNCTIONS = {
        'basic': ['+', '-', '*', '/', '^', '%'],
        'trigonometric': ['sin', 'cos', 'tan', 'asin', 'acos', 'atan'],
        'logarithmic': ['log', 'ln', 'exp'],
        'statistical': ['mean', 'std', 'var'],
        'advanced': ['sqrt', 'abs', 'factorial', 'mod']
    }
    
    # 支持的常量
    SUPPORTED_CONSTANTS = {
        'pi': 3.141592653589793,
        'π': 3.141592653589793,  # 希腊字母π
        'e': 2.718281828459045,
        'inf': float('inf')
    }

class DevelopmentConfig(Config):
    """开发环境配置"""
    DEBUG = True

class ProductionConfig(Config):
    """生产环境配置"""
    DEBUG = False

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}