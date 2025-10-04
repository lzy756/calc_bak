import pytest
import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.main import app
from app.services.calculator_service import CalculatorService


class TestCalculatorAPI:
    """计算器API测试类"""
    
    def setup_method(self):
        self.app = app.test_client()
        self.app.testing = True
        self.calculator_service = CalculatorService()
    
    def test_calculate_endpoint_success(self):
        """测试计算端点成功情况"""
        # 测试基本运算
        response = self.app.post('/api/calculate', json={
            'expression': '2 + 3',
            'precision': 2
        })
        assert response.status_code == 200
        data = response.get_json()
        assert data['status'] == 'success'
        assert data['result'] == 5
        assert data['expression'] == '2 + 3'
        assert data['precision'] == 2
        
        # 测试复杂表达式
        response = self.app.post('/api/calculate', json={
            'expression': 'sin(π/2) + log(100)',
            'precision': 5
        })
        assert response.status_code == 200
        data = response.get_json()
        assert data['status'] == 'success'
        assert abs(data['result'] - 3) < 1e-10
        assert data['precision'] == 5
    
    def test_calculate_endpoint_error(self):
        """测试计算端点错误情况"""
        # 测试无效表达式
        response = self.app.post('/api/calculate', json={
            'expression': '2 + ',
            'precision': 2
        })
        assert response.status_code == 200
        data = response.get_json()
        assert data['status'] == 'error'
        assert data['result'] is None
        assert 'error' in data
        
        # 测试除零错误
        response = self.app.post('/api/calculate', json={
            'expression': '1 / 0',
            'precision': 2
        })
        assert response.status_code == 200
        data = response.get_json()
        assert data['status'] == 'error'
        assert data['result'] is None
        assert '除零错误' in data['error']
        
        # 测试无效精度
        response = self.app.post('/api/calculate', json={
            'expression': '2 + 2',
            'precision': 0
        })
        assert response.status_code == 200
        data = response.get_json()
        assert data['status'] == 'error'
        assert data['result'] is None
        assert '精度必须在1到15之间' in data['error']
    
    def test_calculate_endpoint_bad_request(self):
        """测试计算端点请求错误"""
        # 测试缺少表达式
        response = self.app.post('/api/calculate', json={
            'precision': 2
        })
        assert response.status_code == 400
        data = response.get_json()
        assert data['status'] == 'error'
        assert '表达式不能为空' in data['error']
        
        # 测试空请求体
        response = self.app.post('/api/calculate', json={})
        assert response.status_code == 400
        data = response.get_json()
        assert data['status'] == 'error'
        assert '请求体不能为空' in data['error']
        
        # 测试无效JSON - Flask的request.get_json()在JSON解析失败时返回None
        response = self.app.post('/api/calculate', data='invalid json')
        assert response.status_code == 400
        data = response.get_json()
        assert data['status'] == 'error'
        assert '请求体不能为空或JSON格式无效' in data['error']
    
    def test_functions_endpoint(self):
        """测试获取函数列表端点"""
        response = self.app.get('/api/functions')
        assert response.status_code == 200
        data = response.get_json()
        assert 'functions' in data
        functions = data['functions']
        
        # 检查基本函数类别
        assert 'basic' in functions
        assert 'trigonometric' in functions
        assert 'logarithmic' in functions
        assert 'statistical' in functions
        assert 'advanced' in functions
        
        # 检查具体函数
        assert '+' in functions['basic']
        assert 'sin' in functions['trigonometric']
        assert 'log' in functions['logarithmic']
        assert 'mean' in functions['statistical']
        assert 'sqrt' in functions['advanced']
    
    def test_constants_endpoint(self):
        """测试获取常量列表端点"""
        response = self.app.get('/api/constants')
        assert response.status_code == 200
        data = response.get_json()
        assert 'constants' in data
        constants = data['constants']
        
        # 检查常量
        assert 'pi' in constants
        assert 'π' in constants
        assert 'e' in constants
        assert 'inf' in constants
        
        # 检查常量值
        assert constants['pi'] == 3.141592653589793
        assert constants['e'] == 2.718281828459045
    
    def test_info_endpoint(self):
        """测试获取计算器信息端点"""
        response = self.app.get('/api/info')
        assert response.status_code == 200
        data = response.get_json()
        
        # 检查基本信息
        assert 'name' in data
        assert 'version' in data
        assert 'description' in data
        assert 'max_expression_length' in data
        assert 'max_precision' in data
        assert 'supported_functions' in data
        assert 'supported_constants' in data
        
        assert data['name'] == '科学计算器'
        assert data['version'] == '1.0.0'
        assert data['description'] == '基于Flask的科学计算器后端'
    
    def test_health_endpoint(self):
        """测试健康检查端点"""
        response = self.app.get('/api/health')
        assert response.status_code == 200
        data = response.get_json()
        
        assert data['status'] == 'healthy'
        assert data['service'] == 'Scientific Calculator API'
        assert data['version'] == '1.0.0'


if __name__ == '__main__':
    pytest.main([__file__, '-v'])