from dataclasses import dataclass
from typing import Any, Dict, List, Optional

@dataclass
class CalculationResponse:
    """计算响应模型"""
    result: Optional[float]
    expression: str
    status: str
    error: Optional[str] = None
    precision: int = 10
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典格式"""
        response = {
            'result': self.result,
            'expression': self.expression,
            'status': self.status,
            'precision': self.precision
        }
        if self.error:
            response['error'] = self.error
        return response

@dataclass
class FunctionsResponse:
    """支持的函数列表响应模型"""
    functions: Dict[str, List[str]]
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典格式"""
        return {
            'functions': self.functions
        }

@dataclass
class ConstantsResponse:
    """支持的常量列表响应模型"""
    constants: Dict[str, float]
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典格式"""
        return {
            'constants': self.constants
        }

@dataclass
class ErrorResponse:
    """错误响应模型"""
    error: str
    status: str = 'error'
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典格式"""
        return {
            'error': self.error,
            'status': self.status
        }