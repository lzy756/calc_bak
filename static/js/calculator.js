// 计算器状态管理
let calculatorState = {
    currentExpression: '',
    currentResult: '0',
    isScientificMode: false,
    calculationHistory: [],
    isLoading: false
};

// DOM元素引用
const elements = {
    expressionDisplay: document.getElementById('expressionDisplay'),
    resultDisplay: document.getElementById('resultDisplay'),
    errorDisplay: document.getElementById('errorDisplay'),
    historyList: document.getElementById('historyList'),
    statusText: document.getElementById('statusText'),
    modeBtn: document.getElementById('modeBtn')
};

// 初始化计算器
function initializeCalculator() {
    updateDisplay();
    loadHistory();
    setupKeyboardSupport();
    updateStatus('就绪');
}

// 更新显示
function updateDisplay() {
    elements.expressionDisplay.textContent = calculatorState.currentExpression || ' ';
    elements.resultDisplay.textContent = calculatorState.currentResult;
    elements.errorDisplay.textContent = '';
}

// 更新状态
function updateStatus(message) {
    elements.statusText.textContent = message;
}

// 添加到表达式
function appendToExpression(value) {
    if (calculatorState.isLoading) return;
    
    // 如果当前结果是错误状态，清除它
    if (calculatorState.currentResult === '错误') {
        calculatorState.currentResult = '0';
    }
    
    calculatorState.currentExpression += value;
    updateDisplay();
    updateStatus('输入中...');
}

// 清除所有
function clearAll() {
    calculatorState.currentExpression = '';
    calculatorState.currentResult = '0';
    calculatorState.isLoading = false;
    updateDisplay();
    updateStatus('已清除');
}

// 删除最后一个字符
function deleteLast() {
    if (calculatorState.isLoading) return;
    
    calculatorState.currentExpression = calculatorState.currentExpression.slice(0, -1);
    updateDisplay();
    updateStatus('删除中...');
}

// 切换模式
function toggleMode() {
    calculatorState.isScientificMode = !calculatorState.isScientificMode;
    const calculator = document.querySelector('.calculator');
    
    if (calculatorState.isScientificMode) {
        calculator.classList.add('scientific-mode');
        elements.modeBtn.textContent = '科学';
        updateStatus('科学模式已启用');
    } else {
        calculator.classList.remove('scientific-mode');
        elements.modeBtn.textContent = '基本';
        updateStatus('基本模式已启用');
    }
}

// 计算表达式
async function calculateExpression() {
    if (calculatorState.isLoading || !calculatorState.currentExpression.trim()) {
        return;
    }
    
    calculatorState.isLoading = true;
    updateStatus('计算中...');
    elements.resultDisplay.classList.remove('error');
    
    try {
        const response = await fetch('/api/calculate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                expression: calculatorState.currentExpression,
                precision: 10
            })
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            calculatorState.currentResult = data.result.toString();
            addToHistory(calculatorState.currentExpression, data.result);
            updateStatus('计算完成');
        } else {
            calculatorState.currentResult = '错误';
            elements.errorDisplay.textContent = data.error || '计算错误';
            elements.resultDisplay.classList.add('error');
            updateStatus('计算错误');
        }
        
    } catch (error) {
        console.error('计算错误:', error);
        calculatorState.currentResult = '错误';
        elements.errorDisplay.textContent = '网络错误，请重试';
        elements.resultDisplay.classList.add('error');
        updateStatus('网络错误');
    } finally {
        calculatorState.isLoading = false;
        updateDisplay();
    }
}

// 添加到历史记录
function addToHistory(expression, result) {
    const historyItem = {
        expression: expression,
        result: result,
        timestamp: new Date().toLocaleTimeString()
    };
    
    calculatorState.calculationHistory.unshift(historyItem);
    
    // 限制历史记录数量
    if (calculatorState.calculationHistory.length > 10) {
        calculatorState.calculationHistory = calculatorState.calculationHistory.slice(0, 10);
    }
    
    saveHistory();
    updateHistoryDisplay();
}

// 更新历史记录显示
function updateHistoryDisplay() {
    elements.historyList.innerHTML = '';
    
    calculatorState.calculationHistory.forEach(item => {
        const historyItem = document.createElement('div');
        historyItem.className = 'history-item';
        historyItem.innerHTML = `
            <div><strong>${item.expression}</strong></div>
            <div>= ${item.result}</div>
            <div style="font-size: 12px; color: #999;">${item.timestamp}</div>
        `;
        historyItem.addEventListener('click', () => {
            calculatorState.currentExpression = item.expression;
            updateDisplay();
        });
        elements.historyList.appendChild(historyItem);
    });
}

// 保存历史记录到本地存储
function saveHistory() {
    try {
        localStorage.setItem('calculatorHistory', JSON.stringify(calculatorState.calculationHistory));
    } catch (error) {
        console.warn('无法保存历史记录到本地存储:', error);
    }
}

// 从本地存储加载历史记录
function loadHistory() {
    try {
        const savedHistory = localStorage.getItem('calculatorHistory');
        if (savedHistory) {
            calculatorState.calculationHistory = JSON.parse(savedHistory);
            updateHistoryDisplay();
        }
    } catch (error) {
        console.warn('无法从本地存储加载历史记录:', error);
    }
}

// 键盘支持
function setupKeyboardSupport() {
    document.addEventListener('keydown', handleKeyPress);
}

// 定义计算器支持的按键映射
const keyMappings = {
    // 基本按键
    basic: {
        // 数字
        '0': () => appendToExpression('0'),
        '1': () => appendToExpression('1'),
        '2': () => appendToExpression('2'),
        '3': () => appendToExpression('3'),
        '4': () => appendToExpression('4'),
        '5': () => appendToExpression('5'),
        '6': () => appendToExpression('6'),
        '7': () => appendToExpression('7'),
        '8': () => appendToExpression('8'),
        '9': () => appendToExpression('9'),
        
        // 运算符
        '+': () => appendToExpression(' + '),
        '-': () => appendToExpression(' - '),
        '*': () => appendToExpression(' * '),
        '/': () => appendToExpression(' / '),
        '.': () => appendToExpression('.'),
        
        // 括号
        '(': () => appendToExpression('('),
        ')': () => appendToExpression(')'),
        
        // 控制键
        'Enter': () => calculateExpression(),
        '=': () => calculateExpression(),
        'Backspace': () => deleteLast(),
        'Escape': () => clearAll()
    },
    
    // 科学模式额外按键
    scientific: {
        's': () => appendToExpression('sin('),
        'c': () => appendToExpression('cos('),
        't': () => appendToExpression('tan('),
        'l': () => appendToExpression('log('),
        'n': () => appendToExpression('ln('),
        'p': () => appendToExpression('π'),
        'e': () => appendToExpression('e'),
        'r': () => appendToExpression('sqrt('),
        '^': () => appendToExpression('^')
    }
};

function handleKeyPress(event) {
    // 如果正在加载，忽略所有输入
    if (calculatorState.isLoading) return;
    
    // 如果按下了修饰键（Ctrl/Alt/Meta），不处理（保留浏览器快捷键）
    if (event.ctrlKey || event.altKey || event.metaKey) {
        return;
    }
    
    const key = event.key;
    let handler = null;
    
    // 查找基本按键处理器
    if (keyMappings.basic[key]) {
        handler = keyMappings.basic[key];
    }
    // 如果是科学模式，查找科学按键处理器
    else if (calculatorState.isScientificMode && keyMappings.scientific[key.toLowerCase()]) {
        handler = keyMappings.scientific[key.toLowerCase()];
    }
    
    // 如果找到了处理器，执行并阻止默认行为
    if (handler) {
        event.preventDefault();
        handler();
    }
    // 否则不做任何处理，让浏览器处理该按键
}

// 页面加载完成后初始化
document.addEventListener('DOMContentLoaded', initializeCalculator);

// 错误处理
window.addEventListener('error', (event) => {
    console.error('JavaScript错误:', event.error);
    updateStatus('发生错误，请刷新页面');
});

// 导出函数供全局使用
window.appendToExpression = appendToExpression;
window.clearAll = clearAll;
window.deleteLast = deleteLast;
window.toggleMode = toggleMode;
window.calculateExpression = calculateExpression;