# 抖音脚本助手 - 专业版

一个基于市场验证知识的智能抖音脚本生成系统，通过分析成功案例和实时趋势，生成高质量、高转化率的短视频脚本。

## 🌟 特性

- **市场验证知识库**：存储和分析成功的抖音案例
- **智能模式提取**：自动提取高转化率的内容模式
- **趋势追踪**：实时监控热门话题和标签
- **性能分析**：基于实际数据评估脚本质量
- **A/B测试**：支持多版本测试和优化
- **多风格支持**：教程、测评、探店等多种风格

## 📦 安装

### 1. 环境要求

- Python 3.8+
- SQLite3 (内置)

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置环境变量

创建 `.env` 文件：

```env
ANTHROPIC_API_KEY=your_api_key_here
ANTHROPIC_BASE_URL=https://open.bigmodel.cn/api/anthropic
MODEL_NAME=glm-4.5-air
```

## 🚀 快速开始

### 1. 初始化知识库

```bash
python3 populate_knowledge_base.py
```

这将添加市场验证的成功脚本和模式到知识库。

### 2. 基础使用

```python
from enhanced_agent import EnhancedDouyinScriptAgent

# 初始化代理
agent = EnhancedDouyinScriptAgent()

# 生成脚本
script = agent.generate_with_knowledge(
    topic="家常红烧肉",
    style="菜谱教程",
    duration="60秒"
)

print(f"标题: {script.title}")
print(f"钩子: {script.hook}")
print(f"内容: {script.main_content}")
print(f"结尾: {script.ending}")
```

### 3. 演示程序

运行演示查看功能：

```bash
python3 simple_demo.py  # 基础演示（无需API key）
python3 demo.py        # 完整演示（需要API key）
```

## 📂 项目结构

```
douyin-script-agent/
├── knowledge_base/          # 知识库模块
│   ├── __init__.py
│   ├── db.py              # 数据库操作
│   ├── patterns.py        # 模式提取
│   ├── analytics.py       # 性能分析
│   ├── utils.py           # 工具函数
│   └── config.py         # 配置文件
├── models.py              # 数据模型
├── prompts.py             # 提示词模板
├── agent.py               # 基础代理
├── enhanced_agent.py      # 增强版代理（主要）
├── requirements.txt       # 依赖列表
├── populate_knowledge_base.py  # 知识库初始化
├── demo.py                # 完整演示
├── simple_demo.py         # 简化演示
├── example_usage.py       # 使用示例
└── README.md              # 项目说明
└── data/                  # 数据目录
    └── knowledge_base.db   # SQLite数据库
```

## 🔧 核心功能

### 1. 脚本生成

```python
# 单个脚本
script = agent.generate_with_knowledge(
    topic="奶茶自制",
    style="美食测评",
    duration="45秒"
)

# 多个变体
scripts = agent.generate_multiple_with_knowledge(
    topic="早餐搭配",
    style="生活技巧",
    count=3
)
```

### 2. 知识库查询

```python
from knowledge_base import KnowledgeDatabase

db = KnowledgeDatabase()

# 查询成功脚本
scripts = db.get_scripts_by_category('food', limit=10)

# 查询顶级模式
patterns = db.get_top_patterns('hook', 'general', 5)

# 查询热门趋势
trends = db.get_trending_keywords('food', 10)
```

### 3. 性能分析

```python
from knowledge_base.analytics import PerformanceAnalyzer

analyzer = PerformanceAnalyzer(db)

# 分析脚本性能
report = analyzer.generate_performance_report(script_id)
print(f"互动率: {report['engagement_rate']}%")
print(f"优势: {report['strengths']}")
print(f"建议: {report['recommendations']}")
```

### 4. A/B测试

```python
# 创建测试变体
variants = agent.create_ab_test(
    topic="咖啡制作",
    style="教程",
    count=2
)

# 更新测试结果
for variant in variants:
    # 模拟数据
    metrics = {
        'views': 1000,
        'likes': 150,
        'comments': 20
    }
    # 更新数据库...
```

## 📊 数据模型

### ScriptRecord

```python
@dataclass
class ScriptRecord:
    id: int
    title: str          # 视频标题
    hook: str           # 前3秒钩子
    style: str          # 内容风格
    main_content: List[str]  # 主体内容
    ending: str         # 结尾引导
    hashtags: List[str] # 标签列表
    bgm_suggestion: str # BGM建议
    duration_estimate: str # 预估时长
    performance_score: float # 表现评分
    views: int          # 观看数
    likes: int          # 点赞数
    comments: int       # 评论数
    shares: int         # 分享数
    completion_rate: float # 完成率
    source: str         # 数据来源
    category: str       # 内容类别
```

### PatternRecord

```python
@dataclass
class PatternRecord:
    id: int
    pattern_type: str          # 模式类型
    pattern_content: str       # 模式内容
    category: str             # 适用类别
    effectiveness_score: float # 效果评分
    usage_count: int          # 使用次数
    examples: List[str]       # 示例列表
```

## ⚙️ 配置说明

### 知识库权重

```python
KNOWLEDGE_WEIGHTS = {
    'market_patterns': 0.4,     # 市场模式权重
    'trending_keywords': 0.3,    # 热词权重
    'historical_performance': 0.2, # 历史表现权重
    'category_preferences': 0.1, # 类别偏好权重
}
```

### 性能阈值

```python
PERFORMANCE_THRESHOLDS = {
    'excellent': 0.8,    # 优秀
    'good': 0.6,        # 良好
    'average': 0.4,     # 一般
    'poor': 0.2,        # 较差
}
```

## 🎯 使用场景

1. **内容创作者**：快速生成高质量脚本
2. **MCN机构**：批量产出标准化内容
3. **品牌营销**：制作产品推广视频
4. **教学培训**：教授短视频制作技巧
5. **数据研究**：分析内容趋势和规律

## 🔍 性能优化

### 1. 数据库优化

- 定期备份：`DATABASE_CONFIG['backup_interval_hours']`
- 记录清理：`DATABASE_CONFIG['cleanup_days_old']`
- 索引优化：自动创建的索引查询

### 2. 缓存策略

- 模式缓存：常用模式内存缓存
- 趋势缓存：热门关键词定期更新
- LLM调用：批量处理减少请求

### 3. 扩展性

- 支持多数据源
- 模块化设计
- 插件式架构

## 📈 监控和分析

### 关键指标

- **完成率**：视频播放完成百分比
- **互动率**：(点赞+评论+分享)/观看数
- **转化率**：关注/购买转化比例
- **传播度**：分享和二次创作

### 优化建议

1. **钩子优化**：前3秒决定留存率
2. **节奏控制**：保持信息密度
3. **情感共鸣**：引发用户情绪反应
4. **价值传递**：提供有用信息

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

## 📞 联系如有问题或建议，请通过以下方式联系：

- 创建 GitHub Issue
- 发送邮件至项目维护者