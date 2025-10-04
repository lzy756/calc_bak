import math
import re
from typing import List, Union, Any
from config import Config

class ExpressionParser:
    """数学表达式解析器"""
    
    def __init__(self):
        self.config = Config()
        self.operators = {
            '+': (1, lambda x, y: x + y),
            '-': (1, lambda x, y: x - y),
            '*': (2, lambda x, y: x * y),
            '/': (2, lambda x, y: x / y),
            '^': (3, lambda x, y: x ** y),
            '%': (2, lambda x, y: x % y),
            'mod': (2, lambda x, y: x % y)
        }
        
        self.functions = {
            'sin': math.sin,
            'cos': math.cos,
            'tan': math.tan,
            'asin': math.asin,
            'acos': math.acos,
            'atan': math.atan,
            'log': math.log10,
            'ln': math.log,
            'exp': math.exp,
            'sqrt': math.sqrt,
            'abs': abs,
            'floor': math.floor,
            'factorial': self._factorial,
            'mean': lambda *args: sum(args) / len(args) if args else 0,
            'std': lambda *args: math.sqrt(sum((x - sum(args)/len(args))**2 for x in args) / len(args)) if len(args) > 1 else 0,
            'var': lambda *args: sum((x - sum(args)/len(args))**2 for x in args) / len(args) if len(args) > 1 else 0
        }
        
        self.constants = {
            'pi': math.pi,
            'π': math.pi,  # 添加希腊字母π的支持
            'e': math.e,
            'inf': float('inf')
        }
    
    def parse_expression(self, expression: str) -> List[Union[str, float]]:
        """将表达式字符串解析为逆波兰表达式"""
        # 预处理表达式
        expression = self._preprocess_expression(expression)
        
        output = []
        operator_stack = []
        
        i = 0
        while i < len(expression):
            char = expression[i]
            
            if char == 'n':
                # 处理一元负号标记
                i += 1
                if i < len(expression) and (expression[i].isdigit() or expression[i] == '.'):
                    number, i = self._parse_number(expression, i)
                    output.append(-number)
                else:
                    raise ValueError("负号后必须跟数字")
                    
            elif char.isdigit() or char == '.':
                # 处理数字
                number, i = self._parse_number(expression, i)
                output.append(number)
                
            elif char.isalpha():
                # 检查是否是mod运算符
                if expression[i:i+3] == 'mod':
                    # 处理mod运算符
                    while (operator_stack and
                           operator_stack[-1] != '(' and
                           operator_stack[-1] in self.operators and
                           self.operators[operator_stack[-1]][0] >= self.operators['mod'][0]):
                        output.append(operator_stack.pop())
                    operator_stack.append('mod')
                    i += 3
                else:
                    # 处理函数名或常量
                    token, i = self._parse_identifier(expression, i)
                    if token in self.functions:
                        operator_stack.append(token)
                    elif token in self.constants:
                        output.append(self.constants[token])
                    else:
                        raise ValueError(f"未知的标识符: {token}")
                    
            elif char == '(':
                operator_stack.append(char)
                i += 1
                
            elif char == ')':
                # 弹出操作符直到遇到左括号
                while operator_stack and operator_stack[-1] != '(':
                    output.append(operator_stack.pop())
                if not operator_stack:
                    raise ValueError("括号不匹配")
                operator_stack.pop()  # 弹出左括号
                
                # 如果栈顶是函数，也弹出
                if operator_stack and operator_stack[-1] in self.functions:
                    output.append(operator_stack.pop())
                i += 1
                    
            elif char in self.operators:
                # 处理运算符
                while (operator_stack and
                       operator_stack[-1] != '(' and
                       operator_stack[-1] in self.operators and
                       self.operators[operator_stack[-1]][0] >= self.operators[char][0]):
                    output.append(operator_stack.pop())
                operator_stack.append(char)
                i += 1
                
            else:
                i += 1
                
        # 将剩余的操作符弹出
        while operator_stack:
            if operator_stack[-1] == '(':
                raise ValueError("括号不匹配")
            output.append(operator_stack.pop())
            
        return output
    
    def _preprocess_expression(self, expression: str) -> str:
        """预处理表达式"""
        # 转换为小写并移除空格
        expression = expression.lower().replace(' ', '')
        
        # 处理负号
        # 处理表达式开头的负号
        if expression.startswith('-'):
            expression = 'n' + expression[1:]
        # 处理运算符或左括号后的负号
        expression = re.sub(r'(?<=[+\-*/^(])\-', 'n', expression)  # 将一元负号标记为'n'
        
        # 处理常量（但要避免替换函数名中的字符）
        # 使用正则表达式确保只替换独立的常量名
        for const in self.constants:
            pattern = r'\b' + re.escape(const) + r'\b'
            expression = re.sub(pattern, str(self.constants[const]), expression)
            
        return expression
    
    def _parse_number(self, expression: str, start: int) -> tuple:
        """解析数字"""
        i = start
        while i < len(expression) and (expression[i].isdigit() or expression[i] == '.'):
            i += 1
        number_str = expression[start:i]
        return float(number_str), i
    
    def _parse_identifier(self, expression: str, start: int) -> tuple:
        """解析标识符（函数名或常量）"""
        i = start
        while i < len(expression) and (expression[i].isalpha() or expression[i] == '_'):
            i += 1
        return expression[start:i], i
    
    def evaluate_rpn(self, rpn: List[Union[str, float]]) -> float:
        """计算逆波兰表达式"""
        stack = []
        
        for token in rpn:
            if isinstance(token, (int, float)):
                stack.append(token)
            elif token in self.operators:
                if len(stack) < 2:
                    raise ValueError("操作数不足")
                b = stack.pop()
                a = stack.pop()
                result = self.operators[token][1](a, b)
                stack.append(result)
            elif token in self.functions:
                if token in ['mean', 'std', 'var']:
                    # 统计函数需要多个参数
                    args = []
                    while stack and isinstance(stack[-1], (int, float)):
                        args.append(stack.pop())
                    if not args:
                        raise ValueError(f"函数 {token} 需要参数")
                    result = self.functions[token](*reversed(args))
                    stack.append(result)
                else:
                    # 单参数函数
                    if not stack:
                        raise ValueError(f"函数 {token} 需要参数")
                    arg = stack.pop()
                    result = self.functions[token](arg)
                    stack.append(result)
            else:
                raise ValueError(f"未知的token: {token}")
                
        if len(stack) != 1:
            raise ValueError("表达式格式错误")
            
        return stack[0]
    
    def _factorial(self, n: float) -> int:
        """计算阶乘，处理浮点数到整数的转换"""
        if not isinstance(n, (int, float)):
            raise ValueError("阶乘参数必须是数字")
        
        # 将浮点数转换为整数，检查是否为非负整数
        if n < 0:
            raise ValueError("阶乘参数不能为负数")
        
        int_n = int(n)
        if int_n != n:
            raise ValueError("阶乘参数必须是整数")
        
        return math.factorial(int_n)
    
    def calculate(self, expression: str, precision: int = 10) -> float:
        """计算表达式并返回结果"""
        try:
            rpn = self.parse_expression(expression)
            result = self.evaluate_rpn(rpn)
            return round(result, precision)
        except ZeroDivisionError:
            raise ZeroDivisionError("除零错误")
        except Exception as e:
            raise ValueError(f"计算错误: {str(e)}")