#!/usr/bin/env python3
"""
增强版抖音脚本助手使用示例
"""

import os
import sys
sys.path.append(os.path.dirname(__file__))

from enhanced_agent import EnhancedDouyinScriptAgent
from knowledge_base import KnowledgeDatabase

def main():
    # 初始化增强版代理
    agent = EnhancedDouyinScriptAgent()

    print("=== 增强版抖音脚本助手 ===\n")

    # 示例1：使用知识库生成脚本
    print("示例1：生成美食教程脚本")
    print("-" * 50)

    script = agent.generate_with_knowledge(
        topic="家常红烧肉",
        style="菜谱教程",
        duration="60秒"
    )

    print(f"标题：{script.title}")
    print(f"钩子：{script.hook}")
    print("\n内容：")
    for i, content in enumerate(script.main_content, 1):
        print(f"  {i}. {content}")
    print(f"\n结尾：{script.ending}")
    print(f"\n标签：{', '.join(script.hashtags)}")
    print(f"BGM建议：{script.bgm_suggestion}")
    print(f"预估时长：{script.duration_estimate}\n")

    # 示例2：生成多个变体
    print("示例2：生成多个脚本变体")
    print("-" * 50)

    scripts = agent.generate_multiple_with_knowledge(
        topic="奶茶自制",
        style="美食测评",
        duration="45秒",
        count=3
    )

    for i, script in enumerate(scripts, 1):
        print(f"\n变体 {i}:")
        print(f"标题：{script.title}")
        print(f"钩子：{script.hook}")
        print(f"结尾：{script.ending}")

    # 示例3：创建A/B测试
    print("\n示例3：创建A/B测试变体")
    print("-" * 50)

    ab_variants = agent.create_ab_test(
        topic="早餐搭配",
        style="生活技巧",
        count=2
    )

    for variant in ab_variants:
        print(f"\n{variant['variant_id']}:")
        print(f"标题：{variant['script'].title}")
        print(f"钩子：{variant['script'].hook}")

    # 示例4：分析脚本性能
    print("\n示例4：脚本性能分析")
    print("-" * 50)

    analysis = agent.analyze_performance(script)
    if 'error' not in analysis:
        print(f"标题：{analysis['title']}")
        print(f"性能评分：{analysis['performance_score']:.2f}")
        print(f"互动率：{analysis['engagement_rate']}%")
        print(f"完成率：{analysis['completion_rate']}%")

        if analysis['strengths']:
            print("\n优势：")
            for strength in analysis['strengths']:
                print(f"  - {strength}")

        if analysis['weaknesses']:
            print("\n改进点：")
            for weakness in analysis['weaknesses']:
                print(f"  - {weakness}")

        if analysis['recommendations']:
            print("\n建议：")
            for rec in analysis['recommendations']:
                print(f"  - {rec}")

    # 示例5：使用知识库查询
    print("\n示例5：查询市场验证的模式")
    print("-" * 50)

    # 查询成功的钩子模式
    hooks = agent.db.get_top_patterns('hook', 'food', 3)
    print("顶级钩子模式：")
    for hook in hooks:
        print(f"  - {hook.pattern_content} (效果分: {hook.effectiveness_score:.2f})")

    # 查询热门趋势
    trends = agent.db.get_trending_keywords('food', 5)
    print("\n热门趋势：")
    for trend in trends:
        print(f"  - {trend.keyword} (热度: {trend.trend_score:.2f})")

if __name__ == "__main__":
    main()