import pytest
import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.services.calculator_service import CalculatorService
from app.utils.expression_parser import ExpressionParser
from app.utils.validators import ExpressionValidator

class TestCalculatorService:
    """计算器服务测试类"""
    
    def setup_method(self):
        self.calculator_service = CalculatorService()
        self.parser = ExpressionParser()
        self.validator = ExpressionValidator()
    
    def test_basic_operations(self):
        """测试基本运算"""
        # 加法
        result = self.calculator_service.calculate_expression("2 + 3")
        assert result.result == 5
        assert result.status == 'success'
        
        # 减法
        result = self.calculator_service.calculate_expression("10 - 4")
        assert result.result == 6
        assert result.status == 'success'
        
        # 乘法
        result = self.calculator_service.calculate_expression("3 * 4")
        assert result.result == 12
        assert result.status == 'success'
        
        # 除法
        result = self.calculator_service.calculate_expression("15 / 3")
        assert result.result == 5
        assert result.status == 'success'
        
        # 负数运算
        result = self.calculator_service.calculate_expression("-5 + 3")
        assert result.result == -2
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("2 * -3")
        assert result.result == -6
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("-10 / -2")
        assert result.result == 5
        assert result.status == 'success'
        
        # 小数运算
        result = self.calculator_service.calculate_expression("2.5 + 3.7")
        assert abs(result.result - 6.2) < 1e-10
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("10.5 / 2.5")
        assert result.result == 4.2
        assert result.status == 'success'
        
        # 幂运算
        result = self.calculator_service.calculate_expression("2 ^ 3")
        assert result.result == 8
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("4 ^ 0.5")
        assert result.result == 2
        assert result.status == 'success'
        
        # 取模运算
        result = self.calculator_service.calculate_expression("10 % 3")
        assert result.result == 1
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("10 mod 3")
        assert result.result == 1
        assert result.status == 'success'
    
    def test_operator_precedence(self):
        """测试运算符优先级"""
        result = self.calculator_service.calculate_expression("2 + 3 * 4")
        assert result.result == 14
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("(2 + 3) * 4")
        assert result.result == 20
        assert result.status == 'success'
        
        # 更多优先级测试
        result = self.calculator_service.calculate_expression("2 + 3 * 4 - 5")
        assert result.result == 9
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("2 * 3 + 4 / 2")
        assert result.result == 8
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("2 ^ 3 * 4")
        assert result.result == 32
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("2 * 3 ^ 2")
        assert result.result == 18
        assert result.status == 'success'
    
    def test_trigonometric_functions(self):
        """测试三角函数"""
        # sin(π/2) = 1
        result = self.calculator_service.calculate_expression("sin(π/2)")
        assert abs(result.result - 1) < 1e-10
        assert result.status == 'success'
        
        # cos(π) = -1
        result = self.calculator_service.calculate_expression("cos(π)")
        assert abs(result.result - (-1)) < 1e-10
        assert result.status == 'success'
        
        # tan(π/4) = 1
        result = self.calculator_service.calculate_expression("tan(π/4)")
        assert abs(result.result - 1) < 1e-10
        assert result.status == 'success'
        
        # 更多三角函数测试
        result = self.calculator_service.calculate_expression("sin(0)")
        assert abs(result.result - 0) < 1e-10
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("cos(0)")
        assert abs(result.result - 1) < 1e-10
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("tan(0)")
        assert abs(result.result - 0) < 1e-10
        assert result.status == 'success'
        
        # 反三角函数
        result = self.calculator_service.calculate_expression("asin(0)")
        assert abs(result.result - 0) < 1e-10
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("asin(1)")
        assert abs(result.result - 1.5707963267948966) < 1e-10  # π/2
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("acos(1)")
        assert abs(result.result - 0) < 1e-10
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("acos(0)")
        assert abs(result.result - 1.5707963267948966) < 1e-10  # π/2
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("atan(0)")
        assert abs(result.result - 0) < 1e-10
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("atan(1)")
        assert abs(result.result - 0.7853981633974483) < 1e-10  # π/4
        assert result.status == 'success'
        
        # 边界情况
        result = self.calculator_service.calculate_expression("sin(π)")
        assert abs(result.result - 0) < 1e-10
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("cos(π/2)")
        assert abs(result.result - 0) < 1e-10
        assert result.status == 'success'
    
    def test_logarithmic_functions(self):
        """测试对数函数"""
        # log(100) = 2
        result = self.calculator_service.calculate_expression("log(100)")
        assert abs(result.result - 2) < 1e-10
        assert result.status == 'success'
        
        # ln(e) = 1
        result = self.calculator_service.calculate_expression("ln(e)")
        assert abs(result.result - 1) < 1e-10
        assert result.status == 'success'
        
        # exp(1) = e
        result = self.calculator_service.calculate_expression("exp(1)")
        assert abs(result.result - 2.718281828459045) < 1e-10
        assert result.status == 'success'
        
        # 更多对数函数测试
        result = self.calculator_service.calculate_expression("log(1000)")
        assert abs(result.result - 3) < 1e-10
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("log(1)")
        assert abs(result.result - 0) < 1e-10
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("ln(1)")
        assert abs(result.result - 0) < 1e-10
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("exp(0)")
        assert abs(result.result - 1) < 1e-10
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("exp(2)")
        assert abs(result.result - 7.38905609893065) < 1e-10
        assert result.status == 'success'
    
    def test_advanced_functions(self):
        """测试高级函数"""
        # sqrt(16) = 4
        result = self.calculator_service.calculate_expression("sqrt(16)")
        assert result.result == 4
        assert result.status == 'success'
        
        # abs(-5) = 5
        result = self.calculator_service.calculate_expression("abs(-5)")
        assert result.result == 5
        assert result.status == 'success'
        
        # factorial(5) = 120
        result = self.calculator_service.calculate_expression("factorial(5)")
        assert result.result == 120
        assert result.status == 'success'
        
        # factorial(3) = 6
        result = self.calculator_service.calculate_expression("factorial(3)")
        assert result.result == 6
        assert result.status == 'success'
        
        # factorial(0) = 1
        result = self.calculator_service.calculate_expression("factorial(0)")
        assert result.result == 1
        assert result.status == 'success'
        
        # 更多高级函数测试
        result = self.calculator_service.calculate_expression("sqrt(25)")
        assert result.result == 5
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("sqrt(2)")
        assert abs(result.result - 1.4142135623730951) < 1e-10
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("abs(5)")
        assert result.result == 5
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("abs(0)")
        assert result.result == 0
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("floor(3.7)")
        assert result.result == 3
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("floor(-3.7)")
        assert result.result == -4
        assert result.status == 'success'
        
        # 统计函数测试
        result = self.calculator_service.calculate_expression("mean(1, 2, 3, 4, 5)")
        assert result.result == 3
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("std(1, 2, 3, 4, 5)")
        assert abs(result.result - 1.4142135623730951) < 1e-10
        assert result.status == 'success'
        
        result = self.calculator_service.calculate_expression("var(1, 2, 3, 4, 5)")
        assert abs(result.result - 2) < 1e-10
        assert result.status == 'success'
    
    def test_constants(self):
        """测试常量"""
        # π
        result = self.calculator_service.calculate_expression("π")
        assert abs(result.result - 3.141592653589793) < 1e-10
        assert result.status == 'success'
        
        # e
        result = self.calculator_service.calculate_expression("e")
        assert abs(result.result - 2.718281828459045) < 1e-10
        assert result.status == 'success'
    
    def test_error_cases(self):
        """测试错误情况"""
        # 除零错误
        result = self.calculator_service.calculate_expression("1 / 0")
        assert result.result is None
        assert result.status == 'error'
        assert '除零错误' in result.error
        
        # 无效表达式
        result = self.calculator_service.calculate_expression("2 + ")
        assert result.result is None
        assert result.status == 'error'
        
        # 括号不匹配
        result = self.calculator_service.calculate_expression("(2 + 3")
        assert result.result is None
        assert result.status == 'error'
        assert '括号不匹配' in result.error
        
        # 阶乘参数为负数
        result = self.calculator_service.calculate_expression("factorial(-1)")
        assert result.result is None
        assert result.status == 'error'
        assert '阶乘参数不能为负数' in result.error
        
        # 阶乘参数为小数
        result = self.calculator_service.calculate_expression("factorial(3.5)")
        assert result.result is None
        assert result.status == 'error'
        assert '阶乘参数必须是整数' in result.error
        
        # 更多错误情况测试
        # 非法字符
        result = self.calculator_service.calculate_expression("2 @ 3")
        assert result.result is None
        assert result.status == 'error'
        
        # 空表达式
        result = self.calculator_service.calculate_expression("")
        assert result.result is None
        assert result.status == 'error'
        
        # 未知函数
        result = self.calculator_service.calculate_expression("unknown(5)")
        assert result.result is None
        assert result.status == 'error'
        
        # 未知常量
        result = self.calculator_service.calculate_expression("unknown_constant")
        assert result.result is None
        assert result.status == 'error'
        
        # 负数开方
        result = self.calculator_service.calculate_expression("sqrt(-1)")
        assert result.result is None
        assert result.status == 'error'
        
        # 对数参数为负数
        result = self.calculator_service.calculate_expression("log(-1)")
        assert result.result is None
        assert result.status == 'error'
        
        # 对数参数为零
        result = self.calculator_service.calculate_expression("log(0)")
        assert result.result is None
        assert result.status == 'error'
        
        # 表达式过长
        long_expression = "1" + "+1" * 500  # 超过1000字符
        result = self.calculator_service.calculate_expression(long_expression)
        assert result.result is None
        assert result.status == 'error'
        assert '表达式过长' in result.error
    
    def test_precision(self):
        """测试精度控制"""
        result = self.calculator_service.calculate_expression("10 / 3", precision=2)
        assert result.result == 3.33
        assert result.precision == 2
        
        result = self.calculator_service.calculate_expression("10 / 3", precision=5)
        assert result.result == 3.33333
        assert result.precision == 5
        
        # 更多精度测试
        result = self.calculator_service.calculate_expression("1 / 7", precision=3)
        assert result.result == 0.143
        assert result.precision == 3
        
        result = self.calculator_service.calculate_expression("sqrt(2)", precision=4)
        assert result.result == 1.4142
        assert result.precision == 4
        
        result = self.calculator_service.calculate_expression("π", precision=6)
        assert result.result == 3.141593
        assert result.precision == 6
        
        # 边界精度测试
        result = self.calculator_service.calculate_expression("1 / 3", precision=1)
        assert result.result == 0.3
        assert result.precision == 1
        
        result = self.calculator_service.calculate_expression("1 / 3", precision=15)
        assert result.result == 0.333333333333333
        assert result.precision == 15
        
        # 测试无效精度
        result = self.calculator_service.calculate_expression("2 + 2", precision=0)
        assert result.result is None
        assert result.status == 'error'
        assert '精度必须在1到15之间' in result.error
        
        result = self.calculator_service.calculate_expression("2 + 2", precision=20)
        assert result.result is None
        assert result.status == 'error'
        assert '精度必须在1到15之间' in result.error

class TestExpressionParser:
    """表达式解析器测试类"""
    
    def setup_method(self):
        self.parser = ExpressionParser()
    
    def test_parse_simple_expression(self):
        """测试简单表达式解析"""
        rpn = self.parser.parse_expression("2 + 3")
        result = self.parser.evaluate_rpn(rpn)
        assert result == 5
    
    def test_parse_complex_expression(self):
        """测试复杂表达式解析"""
        rpn = self.parser.parse_expression("(2 + 3) * 4 - 5")
        result = self.parser.evaluate_rpn(rpn)
        assert result == 15
    
    def test_parse_with_functions(self):
        """测试带函数的表达式解析"""
        rpn = self.parser.parse_expression("sin(π/2) + log(100)")
        result = self.parser.evaluate_rpn(rpn)
        assert abs(result - 3) < 1e-10
    
    def test_parse_edge_cases(self):
        """测试表达式解析器边界情况"""
        # 测试复杂嵌套表达式
        rpn = self.parser.parse_expression("(2 + 3) * (4 - 1)")
        result = self.parser.evaluate_rpn(rpn)
        assert result == 15
        
        # 测试多层嵌套
        rpn = self.parser.parse_expression("((2 + 3) * (4 - 1)) / 5")
        result = self.parser.evaluate_rpn(rpn)
        assert result == 3
        
        # 测试函数嵌套
        rpn = self.parser.parse_expression("sqrt(16) + sin(π/2)")
        result = self.parser.evaluate_rpn(rpn)
        assert abs(result - 5) < 1e-10
        
        # 测试复杂函数组合
        rpn = self.parser.parse_expression("sin(π/2) * cos(0) + log(100)")
        result = self.parser.evaluate_rpn(rpn)
        assert abs(result - 3) < 1e-10
        
        # 测试统计函数
        rpn = self.parser.parse_expression("mean(1, 2, 3, 4, 5)")
        result = self.parser.evaluate_rpn(rpn)
        assert result == 3
        
        rpn = self.parser.parse_expression("std(1, 2, 3, 4, 5)")
        result = self.parser.evaluate_rpn(rpn)
        assert abs(result - 1.4142135623730951) < 1e-10
        
        rpn = self.parser.parse_expression("var(1, 2, 3, 4, 5)")
        result = self.parser.evaluate_rpn(rpn)
        assert abs(result - 2) < 1e-10
    
    def test_parse_error_cases(self):
        """测试表达式解析器错误情况"""
        # 测试括号不匹配
        with pytest.raises(ValueError, match="括号不匹配"):
            self.parser.parse_expression("(2 + 3")
        
        # 测试未知标识符
        with pytest.raises(ValueError, match="未知的标识符"):
            self.parser.parse_expression("unknown(5)")
        
        # 测试操作数不足
        with pytest.raises(ValueError, match="操作数不足"):
            self.parser.evaluate_rpn([2.0, '+'])
        
        # 测试表达式格式错误
        with pytest.raises(ValueError, match="表达式格式错误"):
            self.parser.evaluate_rpn([2.0, 3.0, '+', 4.0])

class TestExpressionValidator:
    """表达式验证器测试类"""
    
    def setup_method(self):
        self.validator = ExpressionValidator()
    
    def test_valid_expressions(self):
        """测试有效表达式"""
        valid_expressions = [
            "2 + 3",
            "(2 + 3) * 4",
            "sin(π/2)",
            "log(100) + sqrt(16)"
        ]
        
        for expr in valid_expressions:
            is_valid, error = self.validator.validate_expression(expr)
            assert is_valid, f"表达式 '{expr}' 应该有效，但验证失败: {error}"
            assert error is None
    
    def test_invalid_expressions(self):
        """测试无效表达式"""
        invalid_cases = [
            ("2 + ", "运算符连续使用错误"),
            ("(2 + 3", "括号不匹配"),
            ("2 @ 3", "表达式包含非法字符"),
            ("", "表达式不能为空")
        ]
        
        for expr, expected_error in invalid_cases:
            is_valid, error = self.validator.validate_expression(expr)
            assert not is_valid, f"表达式 '{expr}' 应该无效"
            assert expected_error in error, f"期望错误包含 '{expected_error}'，但得到 '{error}'"
    
    def test_precision_validation(self):
        """测试精度验证"""
        # 有效精度
        is_valid, error = self.validator.validate_precision(5)
        assert is_valid
        assert error is None
        
        # 无效精度
        is_valid, error = self.validator.validate_precision(0)
        assert not is_valid
        assert '精度必须在1到15之间' in error
        
        is_valid, error = self.validator.validate_precision(20)
        assert not is_valid
        assert '精度必须在1到15之间' in error
    
    def test_validator_edge_cases(self):
        """测试验证器边界情况"""
        # 测试有效边界情况
        valid_cases = [
            "2 * -3",  # 乘号后跟负号
            "-10 / -2",  # 除号后跟负号
            "2 + (-3)",  # 括号内的负数
            "sin(-π/2)",  # 函数内的负数
            "mean(1,2,3,4,5)",  # 带逗号的函数参数
            "std(1, 2, 3, 4, 5)",  # 带空格的函数参数
            "var(1,2,3,4,5)",  # 不带空格的函数参数
            "2^3",  # 幂运算
            "10%3",  # 取模运算
            "10 mod 3",  # mod运算
            "2.5 + 3.7",  # 小数运算
            "1e-10",  # 科学计数法（虽然不支持，但字符是合法的）
        ]
        
        for expr in valid_cases:
            is_valid, error = self.validator.validate_expression(expr)
            assert is_valid, f"表达式 '{expr}' 应该有效，但验证失败: {error}"
            assert error is None
    
    def test_validator_invalid_edge_cases(self):
        """测试验证器无效边界情况"""
        invalid_cases = [
            ("2 + + 3", "运算符连续使用错误"),  # 连续运算符
            ("2 * * 3", "运算符连续使用错误"),  # 连续运算符
            ("2 + 3 *", "运算符连续使用错误"),  # 表达式以运算符结尾
            ("(2 + 3))", "括号不匹配"),  # 括号不匹配
            ("2 + 3)", "括号不匹配"),  # 括号不匹配
            ("2 @ 3", "表达式包含非法字符"),  # 非法字符
            ("2 # 3", "表达式包含非法字符"),  # 非法字符
            ("", "表达式不能为空"),  # 空表达式
            ("   ", "表达式不能为空"),  # 只有空格的表达式
            ("2 + 3a", "表达式包含非法字符"),  # 非法字符
            ("sin(2, 3, 4)", "函数 sin 不支持多个参数"),  # 不支持多参数的sin函数
        ]
        
        for expr, expected_error in invalid_cases:
            is_valid, error = self.validator.validate_expression(expr)
            assert not is_valid, f"表达式 '{expr}' 应该无效"
            assert expected_error in error, f"期望错误包含 '{expected_error}'，但得到 '{error}'"

if __name__ == '__main__':
    pytest.main([__file__, '-v'])