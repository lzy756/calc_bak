import re
from typing import Tuple, Optional
from config import Config

class ExpressionValidator:
    """表达式验证器"""
    
    def __init__(self):
        self.config = Config()
        
    def validate_expression(self, expression: str) -> Tuple[bool, Optional[str]]:
        """
        验证数学表达式
        
        Args:
            expression: 要验证的表达式字符串
            
        Returns:
            Tuple[bool, Optional[str]]: (是否有效, 错误信息)
        """
        if not expression or not isinstance(expression, str) or expression.strip() == "":
            return False, "表达式不能为空"
            
        # 检查表达式长度
        if len(expression) > self.config.MAX_EXPRESSION_LENGTH:
            return False, f"表达式过长，最大长度为{self.config.MAX_EXPRESSION_LENGTH}"
            
        # 检查非法字符
        valid_chars = r'[0-9+\-*/().^%πe, \t\n\r\f\v]'
        function_pattern = r'sin|cos|tan|asin|acos|atan|log|ln|exp|sqrt|abs|factorial|mod|mean|std|var|floor'
        
        # 移除所有支持的函数名和空格，然后检查剩余字符
        temp_expr = expression.lower()
        temp_expr = re.sub(function_pattern, '', temp_expr)
        temp_expr = re.sub(r'\s+', '', temp_expr)
        
        # 检查剩余字符是否合法
        invalid_chars = re.findall(r'[^0-9+\-*/().^%πe,]', temp_expr)
        if invalid_chars:
            return False, f"表达式包含非法字符: {set(invalid_chars)}"
            
        # 检查括号匹配
        if not self._check_parentheses(expression):
            return False, "括号不匹配"
            
        # 检查运算符连续使用
        if self._has_consecutive_operators(expression):
            return False, "运算符连续使用错误"
            
        # 检查函数参数格式
        # 单参数函数不能有逗号
        single_arg_functions = ['sin', 'cos', 'tan', 'asin', 'acos', 'atan', 'log', 'ln', 'exp', 'sqrt', 'abs', 'factorial', 'floor']
        for func in single_arg_functions:
            pattern = rf'\b{func}\s*\([^)]*,[^)]*\)'
            if re.search(pattern, expression.lower()):
                return False, f"函数 {func} 不支持多个参数"
        
        return True, None
    
    def _check_parentheses(self, expression: str) -> bool:
        """检查括号是否匹配"""
        stack = []
        for char in expression:
            if char == '(':
                stack.append(char)
            elif char == ')':
                if not stack:
                    return False
                stack.pop()
        return len(stack) == 0
    
    def _has_consecutive_operators(self, expression: str) -> bool:
        """检查是否有连续的运算符"""
        # 清理表达式中的函数名
        cleaned = re.sub(r'sin|cos|tan|asin|acos|atan|log|ln|exp|sqrt|abs|factorial|mod|mean|std|var|floor', '', expression.lower())
        cleaned = re.sub(r'\s+', '', cleaned)
        
        # 检查连续的运算符（允许乘号后跟负号）
        # 模式匹配：两个或更多连续运算符，但不包括 *- 和 /- 的情况
        pattern = r'[+\-*/^%]{2,}'
        matches = re.finditer(pattern, cleaned)
        for match in matches:
            matched_text = match.group()
            # 如果匹配到 *- 或 /-，这是合法的（如 2 * -3, -10 / -2）
            if matched_text not in ['*-', '/-']:
                return True
        
        # 检查表达式以运算符结尾
        if cleaned and cleaned[-1] in '+-*/^%':
            return True
            
        return False
    
    def validate_precision(self, precision: int) -> Tuple[bool, Optional[str]]:
        """验证精度参数"""
        if not isinstance(precision, int):
            return False, "精度必须是整数"
            
        if precision < 1 or precision > self.config.MAX_PRECISION:
            return False, f"精度必须在1到{self.config.MAX_PRECISION}之间"
            
        return True, None