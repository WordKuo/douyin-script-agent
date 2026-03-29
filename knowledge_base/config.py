"""
知识库配置
"""

# 知识库权重配置
KNOWLEDGE_WEIGHTS = {
    'market_patterns': 0.4,  # 市场验证模式权重
    'trending_keywords': 0.3,  # 热门关键词权重
    'historical_performance': 0.2,  # 历史表现权重
    'category_preferences': 0.1,  # 类别偏好权重
}

# 性能阈值
PERFORMANCE_THRESHOLDS = {
    'excellent': 0.8,  # 优秀阈值
    'good': 0.6,  # 良好阈值
    'average': 0.4,  # 一般阈值
    'poor': 0.2,  # 较差阈值
}

# 内容长度限制
CONTENT_LENGTH_LIMITS = {
    'title': {'min': 5, 'max': 40},  # 标题长度限制
    'hook': {'min': 10, 'max': 30},  # 钩子长度限制
    'main_content_item': {'min': 10, 'max': 100},  # 每个内容项的长度限制
    'ending': {'min': 20, 'max': 100},  # 结尾长度限制
}

# 热门标签
TRENDING_HASHTAGS = {
    'food': [
        '#美食探店', '#美食教程', '#美食分享', '#家常菜', '#快手菜',
        '#减脂餐', '#健康饮食', '#甜品', '#饮品', #特色小吃'
    ],
    'lifestyle': [
        '#生活技巧', '#好物推荐', '#开箱', '#测评', '#经验分享',
        '#职场', '#学习', '#健身', '#旅行'
    ],
    'entertainment': [
        '#搞笑', '#剧情', '#挑战', '#才艺', '#音乐',
        '#舞蹈', '#游戏', '#萌宠'
    ]
}

# 成功脚本模式
SUCCESS_PATTERNS = {
    'hooks': [
        "疑问式开头：提出引人思考的问题",
        "感叹式开头：表达强烈情绪",
        "悬念式开头：制造好奇感",
        "痛点式开头：直击用户需求"
    ],
    'structures': [
        "问题-解决方案-效果展示",
        "对比展示-结果揭晓-经验总结",
        "挑战过程-困难解决-成功喜悦",
        "新手小白-学习过程-专业展示"
    ],
    'endings': [
        "行动号召型：明确引导用户点赞关注",
        "互动引导型：鼓励用户评论分享",
        "悬念预告型：暗示下期内容精彩",
        "价值总结型：强调核心收获"
    ]
}

# A/B测试配置
AB_TEST_CONFIG = {
    'sample_size': 100,  # 最小样本量
    'test_duration_days': 7,  # 测试持续时间（天）
    'confidence_threshold': 0.95,  # 置信度阈值
    'metrics_to_track': ['views', 'completion_rate', 'engagement_rate'],  # 追踪的指标
}

# 数据库配置
DATABASE_CONFIG = {
    'backup_interval_hours': 24,  # 备份间隔（小时）
    'max_records_per_category': 1000,  # 每个类别最大记录数
    'cleanup_days_old': 90,  # 清理超过90天的旧记录
}

# API配置
API_CONFIG = {
    'timeout_seconds': 30,  # 请求超时时间
    'max_retries': 3,  # 最大重试次数
    'rate_limit_per_minute': 60,  # 每分钟请求限制
}