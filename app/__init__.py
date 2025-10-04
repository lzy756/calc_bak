from flask import Flask
from config import config

def create_app(config_name='default'):
    """创建Flask应用工厂函数"""
    app = Flask(__name__, template_folder='../templates', static_folder='../static')
    
    # 加载配置
    app.config.from_object(config[config_name])
    
    # 注册蓝图
    from app.routes.calculator import calculator_bp
    from app.routes.static_routes import static_bp
    
    app.register_blueprint(calculator_bp, url_prefix=app.config['API_PREFIX'])
    app.register_blueprint(static_bp)
    
    return app