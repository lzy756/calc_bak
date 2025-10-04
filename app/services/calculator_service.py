from typing import Optional, Dict, Any
from app.utils.expression_parser import ExpressionParser
from app.utils.validators import ExpressionValidator
from app.models.response_models import CalculationResponse, FunctionsResponse, ConstantsResponse, ErrorResponse
from config import Config

class CalculatorService:
    """计算器服务类"""
    
    def __init__(self):
        self.parser = ExpressionParser()
        self.validator = ExpressionValidator()
        self.config = Config()
    
    def calculate_expression(self, expression: str, precision: int = 10) -> CalculationResponse:
        """
        计算数学表达式
        
        Args:
            expression: 数学表达式字符串
            precision: 结果精度
            
        Returns:
            CalculationResponse: 计算结果响应
        """
        try:
            # 验证输入
            is_valid, error_msg = self.validator.validate_expression(expression)
            if not is_valid:
                return CalculationResponse(
                    result=None,
                    expression=expression,
                    status='error',
                    error=error_msg,
                    precision=precision
                )
            
            # 验证精度
            is_valid_precision, precision_error = self.validator.validate_precision(precision)
            if not is_valid_precision:
                return CalculationResponse(
                    result=None,
                    expression=expression,
                    status='error',
                    error=precision_error,
                    precision=precision
                )
            
            # 计算表达式
            result = self.parser.calculate(expression, precision)
            
            return CalculationResponse(
                result=result,
                expression=expression,
                status='success',
                precision=precision
            )
            
        except ValueError as e:
            return CalculationResponse(
                result=None,
                expression=expression,
                status='error',
                error=str(e),
                precision=precision
            )
        except ZeroDivisionError:
            return CalculationResponse(
                result=None,
                expression=expression,
                status='error',
                error='除零错误',
                precision=precision
            )
        except OverflowError:
            return CalculationResponse(
                result=None,
                expression=expression,
                status='error',
                error='数值溢出',
                precision=precision
            )
        except Exception as e:
            return CalculationResponse(
                result=None,
                expression=expression,
                status='error',
                error=f'计算错误: {str(e)}',
                precision=precision
            )
    
    def get_supported_functions(self) -> FunctionsResponse:
        """获取支持的函数列表"""
        return FunctionsResponse(functions=self.config.SUPPORTED_FUNCTIONS)
    
    def get_supported_constants(self) -> ConstantsResponse:
        """获取支持的常量列表"""
        return ConstantsResponse(constants=self.config.SUPPORTED_CONSTANTS)
    
    def get_calculator_info(self) -> Dict[str, Any]:
        """获取计算器信息"""
        return {
            'name': '科学计算器',
            'version': '1.0.0',
            'description': '基于Flask的科学计算器后端',
            'max_expression_length': self.config.MAX_EXPRESSION_LENGTH,
            'max_precision': self.config.MAX_PRECISION,
            'supported_functions': self.config.SUPPORTED_FUNCTIONS,
            'supported_constants': self.config.SUPPORTED_CONSTANTS
        }