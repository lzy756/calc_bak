from flask import Blueprint, request, jsonify
from app.services.calculator_service import CalculatorService
from app.models.response_models import CalculationResponse, FunctionsResponse, ConstantsResponse, ErrorResponse

# 创建蓝图
calculator_bp = Blueprint('calculator', __name__)
calculator_service = CalculatorService()

@calculator_bp.route('/calculate', methods=['POST'])
def calculate():
    """计算数学表达式"""
    try:
        # 使用silent=True来避免在JSON解析失败时抛出异常
        data = request.get_json(silent=True)
        
        if data is None:
            error_response = ErrorResponse("请求体不能为空或JSON格式无效")
            return jsonify(error_response.to_dict()), 400
            
        if not data:
            error_response = ErrorResponse("请求体不能为空")
            return jsonify(error_response.to_dict()), 400
            
        expression = data.get('expression')
        precision = data.get('precision', 10)
        
        if not expression:
            error_response = ErrorResponse("表达式不能为空")
            return jsonify(error_response.to_dict()), 400
            
        # 计算表达式
        result = calculator_service.calculate_expression(expression, precision)
        
        return jsonify(result.to_dict()), 200
        
    except Exception as e:
        error_response = ErrorResponse(f"服务器错误: {str(e)}")
        return jsonify(error_response.to_dict()), 500

@calculator_bp.route('/functions', methods=['GET'])
def get_functions():
    """获取支持的函数列表"""
    try:
        functions_response = calculator_service.get_supported_functions()
        return jsonify(functions_response.to_dict()), 200
    except Exception as e:
        error_response = ErrorResponse(f"获取函数列表失败: {str(e)}")
        return jsonify(error_response.to_dict()), 500

@calculator_bp.route('/constants', methods=['GET'])
def get_constants():
    """获取支持的常量列表"""
    try:
        constants_response = calculator_service.get_supported_constants()
        return jsonify(constants_response.to_dict()), 200
    except Exception as e:
        error_response = ErrorResponse(f"获取常量列表失败: {str(e)}")
        return jsonify(error_response.to_dict()), 500

@calculator_bp.route('/info', methods=['GET'])
def get_info():
    """获取计算器信息"""
    try:
        info = calculator_service.get_calculator_info()
        return jsonify(info), 200
    except Exception as e:
        error_response = ErrorResponse(f"获取计算器信息失败: {str(e)}")
        return jsonify(error_response.to_dict()), 500

@calculator_bp.route('/health', methods=['GET'])
def health_check():
    """健康检查端点"""
    return jsonify({
        'status': 'healthy',
        'service': 'Scientific Calculator API',
        'version': '1.0.0'
    }), 200