#!/usr/bin/env python3
"""
简化的抖音脚本助手演示
展示知识库功能，不依赖LLM API
"""

import os
import sys
sys.path.append(os.path.dirname(__file__))

def main():
    print("=== 抖音脚本助手 - 知识库演示 ===\n")

    # 1. 知识库初始化演示
    print("1. 知识库初始化")
    print("-" * 30)

    from knowledge_base import KnowledgeDatabase

    # 确保数据目录存在
    data_dir = os.path.join(os.path.dirname(__file__), 'data')
    os.makedirs(data_dir, exist_ok=True)

    db = KnowledgeDatabase()
    print(f"   ✓ 数据库路径: {db.db_path}")

    # 2. 查询演示脚本数据
    print("\n2. 查询市场验证的脚本")
    print("-" * 30)

    # 获取美食类别的脚本
    food_scripts = db.get_scripts_by_category('food', limit=3)
    print(f"   找到 {len(food_scripts)} 个美食脚本:")

    for script in food_scripts:
        print(f"\n   脚本ID: {script.id}")
        print(f"   标题: {script.title}")
        print(f"   风格: {script.style}")
        print(f"   钩子: {script.hook}")
        print(f"   完成率: {script.completion_rate:.2%}")
        print(f"   表现评分: {script.performance_score:.2f}")
        print(f"   来源: {script.source}")

    # 3. 模式查询演示
    print("\n3. 查询成功模式")
    print("-" * 30)

    # 获取钩子模式
    hooks = db.get_top_patterns('hook', 'general', 3)
    print("   顶级钩子模式:")
    for hook in hooks:
        print(f"     - {hook.pattern_content} (效果分: {hook.effectiveness_score:.2f})")
        print(f"       使用次数: {hook.usage_count}")

    # 获取结构模式
    structures = db.get_top_patterns('structure', 'general', 2)
    print("\n   成功结构模板:")
    for struct in structures:
        print(f"     - {struct.pattern_content} (效果分: {struct.effectiveness_score:.2f})")

    # 4. 趋势查询演示
    print("\n4. 热门趋势查询")
    print("-" * 30)

    trends = db.get_trending_keywords('food', 5)
    print("   食品类热门趋势:")
    for trend in trends:
        print(f"     - {trend.keyword}")
        print(f"       热度: {trend.trend_score:.2f}")
        print(f"       增长率: {trend.growth_rate:.2%}")

    # 5. 脚本分析演示
    print("\n5. 脚本分析功能")
    print("-" * 30)

    from knowledge_base.analytics import PerformanceAnalyzer
    analyzer = PerformanceAnalyzer(db)

    if food_scripts:
        # 计算互动率
        script = food_scripts[0]
        engagement_rate = analyzer.calculate_engagement_rate(script)
        completion_score = analyzer.calculate_completion_score(script)

        print(f"   分析脚本: {script.title}")
        print(f"   互动率: {engagement_rate:.2%}")
        print(f"   完成评分: {completion_score:.2f}")

    # 6. 模式提取演示
    print("\n6. 模式提取演示")
    print("-" * 30)

    from knowledge_base.patterns import PatternExtractor
    extractor = PatternExtractor(db)

    # 准备示例脚本
    example_scripts = [
        {
            'title': '测试脚本1',
            'hook': '为什么这个方法这么神奇？',
            'main_content': ['步骤1', '步骤2', '步骤3'],
            'ending': '赶紧试试吧！',
            'hashtags': ['#测试', '#教程']
        },
        {
            'title': '测试脚本2',
            'hook': '震惊！这个秘密终于曝光了！',
            'main_content': ['开始', '过程', '结果'],
            'ending': '喜欢就点赞关注！',
            'hashtags': ['#揭秘', '#分享']
        }
    ]

    # 提取模式
    patterns = extractor.extract_hook_patterns(example_scripts)
    print(f"   提取了 {len(patterns)} 个钩子模式")

    for pattern in patterns:
        print(f"     - {pattern.pattern_content}")
        print(f"       效果评分: {pattern.effectiveness_score:.2f}")

    # 7. 脚本质量评分演示
    print("\n7. 脚本质量评分")
    print("-" * 30)

    for script in example_scripts:
        score = extractor.analyze_script_effectiveness(script)
        print(f"   脚本: {script['title']}")
        print(f"   质量评分: {score:.2f}")

    print("\n=== 演示完成 ===")
    print("\n知识库功能说明:")
    print("1. 存储市场验证的成功脚本")
    print("2. 提取可重用的内容模式")
    print("3. 跟踪热门趋势和关键词")
    print("4. 分析脚本性能表现")
    print("5. 支持A/B测试和优化建议")

    print("\n下一步:")
    print("1. 配置 ANTHROPIC_API_KEY 环境变量")
    print("2. 运行 'pip install -r requirements.txt' 安装依赖")
    print("3. 运行 'python3 enhanced_agent.py' 使用完整功能")

if __name__ == "__main__":
    main()