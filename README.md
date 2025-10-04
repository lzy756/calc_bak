# 科学计算器 - Flask后端项目

## 功能特性

### 🧮 计算功能
- **基本运算**: 加减乘除、幂运算、取模
- **三角函数**: sin, cos, tan, asin, acos, atan
- **对数指数**: log, ln, exp
- **统计函数**: 平均值(mean), 标准差(std), 方差(var)
- **高级函数**: 平方根(sqrt), 绝对值(abs), 阶乘(factorial)
- **常量支持**: π, e, 无穷大(inf)
- **括号运算**: 完整的括号优先级支持

### 🎨 前端界面
- **响应式设计**: 适配桌面和移动设备
- **双模式**: 基本模式/科学模式切换
- **历史记录**: 自动保存计算历史
- **实时预览**: 表达式实时显示
- **键盘支持**: 完整的键盘快捷键
- **错误处理**: 友好的错误提示

### 🔧 技术特性
- **表达式解析**: 自定义逆波兰表达式解析器
- **输入验证**: 完整的表达式验证
- **错误处理**: 全面的异常处理机制
- **RESTful API**: 标准的API设计
- **模块化架构**: 清晰的代码结构

## 快速开始

### 环境要求
- Python 3.7+
- Flask 2.3.3

### 安装依赖
```bash
pip install -r requirements.txt
```

### 启动应用
```bash
python run.py
```

应用将在 `http://localhost:5000` 启动

### 直接运行
```bash
python app/main.py
```

## API文档

### 计算表达式
**端点**: `POST /api/calculate`

**请求体**:
```json
{
    "expression": "sin(π/2) + log(100, 10)",
    "precision": 10
}
```

**响应**:
```json
{
    "result": 2.0,
    "expression": "sin(π/2) + log(100, 10)",
    "status": "success",
    "precision": 10
}
```

### 获取支持的函数
**端点**: `GET /api/functions`

**响应**:
```json
{
    "functions": {
        "basic": ["+", "-", "*", "/", "^", "%"],
        "trigonometric": ["sin", "cos", "tan", "asin", "acos", "atan"],
        "logarithmic": ["log", "ln", "exp"],
        "statistical": ["mean", "std", "var"],
        "advanced": ["sqrt", "abs", "factorial", "mod"]
    }
}
```

### 获取支持的常量
**端点**: `GET /api/constants`

**响应**:
```json
{
    "constants": {
        "pi": 3.141592653589793,
        "e": 2.718281828459045,
        "inf": "Infinity"
    }
}
```

### 健康检查
**端点**: `GET /api/health`

**响应**:
```json
{
    "status": "healthy",
    "service": "Scientific Calculator API",
    "version": "1.0.0"
}
```

## 项目结构

```
scientific-calculator/
├── app/                    # 应用主目录
│   ├── __init__.py        # 应用工厂
│   ├── main.py            # 应用入口
│   ├── routes/            # 路由模块
│   │   ├── calculator.py  # 计算器API路由
│   │   └── static_routes.py # 静态页面路由
│   ├── services/          # 业务逻辑
│   │   └── calculator_service.py
│   ├── utils/             # 工具模块
│   │   ├── expression_parser.py
│   │   └── validators.py
│   └── models/            # 数据模型
│       └── response_models.py
├── static/                # 静态文件
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── calculator.js
├── templates/             # 模板文件
│   └── index.html
├── tests/                 # 测试文件
├── config.py              # 配置文件
├── requirements.txt       # 依赖列表
├── run.py                # 启动脚本
└── README.md             # 项目文档
```

## 使用示例

### 基本运算
```
2 + 3 * 4          # = 14
(2 + 3) * 4        # = 20
10 / 3             # = 3.3333333333
2 ^ 3              # = 8
10 % 3             # = 1
```

### 科学计算
```
sin(π/2)           # = 1
cos(π)             # = -1
log(100)           # = 2
ln(e)              # = 1
sqrt(16)           # = 4
abs(-5)            # = 5
factorial(5)       # = 120
```

### 统计函数
```
mean(1, 2, 3, 4, 5)    # = 3
std(1, 2, 3, 4, 5)     # = 1.4142135624
var(1, 2, 3, 4, 5)     # = 2
```

## 前端功能

### 键盘快捷键
- **数字/运算符**: 直接输入
- **Enter/Equal**: 计算结果
- **Backspace**: 删除最后一个字符
- **Escape**: 清除所有
- **科学模式快捷键**:
  - `s`: sin(
  - `c`: cos(
  - `t`: tan(
  - `l`: log(
  - `n`: ln(
  - `p`: π
  - `e`: e
  - `r`: sqrt(
  - `^`: 幂运算

### 界面特性
- **模式切换**: 点击"基本"/"科学"按钮切换
- **历史记录**: 点击历史项可重新使用
- **实时错误提示**: 输入错误时立即显示
- **响应式布局**: 自动适配不同屏幕尺寸

## 开发说明

### 添加新函数
1. 在 `config.py` 的 `SUPPORTED_FUNCTIONS` 中添加函数名
2. 在 `expression_parser.py` 的 `functions` 字典中添加实现
3. 在前端HTML中添加对应的按钮

### 自定义配置
修改 `config.py` 文件中的配置项：
- `MAX_EXPRESSION_LENGTH`: 最大表达式长度
- `MAX_PRECISION`: 最大计算精度
- `SUPPORTED_FUNCTIONS`: 支持的函数列表
- `SUPPORTED_CONSTANTS`: 支持的常量列表

## 许可证

None

## 贡献

欢迎提交Issue和Pull Request来改进这个项目！