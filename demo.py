#!/usr/bin/env python3
"""
抖音脚本助手演示程序
展示增强版功能：市场验证、知识库集成、性能分析
"""

import os
import sys
sys.path.append(os.path.dirname(__file__))

def main():
    print("=== 抖音脚本助手 - 专业版演示 ===\n")

    # 初始化知识库
    print("1. 初始化知识库...")
    from knowledge_base import KnowledgeDatabase

    # 创建数据目录（如果不存在）
    os.makedirs(os.path.join(os.path.dirname(__file__), 'data'), exist_ok=True)

    db = KnowledgeDatabase()
    print("   ✓ 知识库已准备就绪\n")

    # 初始化增强版代理
    print("2. 启动增强版脚本代理...")
    try:
        from enhanced_agent import EnhancedDouyinScriptAgent
        agent = EnhancedDouyinScriptAgent()
        print("   ✓ 增强版代理已启动\n")
    except Exception as e:
        print(f"   ✗ 启动失败: {e}")
        return

    # 演示1：基础脚本生成
    print("3. 演示1：基础脚本生成")
    print("-" * 40)

    basic_script = agent.generate_with_knowledge(
        topic="麻辣小龙虾",
        style="美食测评",
        duration="60秒"
    )

    print(f"标题: {basic_script.title}")
    print(f"钩子: {basic_script.hook}")
    print(f"内容: {' → '.join(basic_script.main_content)}")
    print(f"结尾: {basic_script.ending}")
    print(f"标签: {', '.join(basic_script.hashtags)}")
    print()

    # 演示2：多变体生成
    print("4. 演示2：多脚本变体生成")
    print("-" * 40)

    variants = agent.generate_multiple_with_knowledge(
        topic="咖啡制作",
        style="教程",
        duration="45秒",
        count=2
    )

    for i, variant in enumerate(variants, 1):
        print(f"\n变体 {i}:")
        print(f"  标题: {variant.title}")
        print(f"  钩子: {variant.hook}")
        print(f"  结尾: {variant.ending}")

    # 演示3：知识库查询
    print("\n5. 演示3：知识库模式查询")
    print("-" * 40)

    # 查询成功的钩子模式
    hooks = db.get_top_patterns('hook', 'food', 3)
    print("顶级钩子模式:")
    for hook in hooks:
        print(f"  - {hook.pattern_content} (效果分: {hook.effectiveness_score:.2f})")

    # 查询热门趋势
    trends = db.get_trending_keywords('food', 5)
    print("\n热门趋势:")
    for trend in trends:
        print(f"  - {trend.keyword} (热度: {trend.trend_score:.2f})")

    # 演示4：性能分析（模拟）
    print("\n6. 演示4：脚本性能分析")
    print("-" * 40)

    # 模拟更新性能数据
    from knowledge_base.db import ScriptRecord
    mock_script = ScriptRecord(
        id=1,
        title="模拟脚本",
        hook="模拟钩子",
        style="教程",
        main_content=["内容1", "内容2"],
        ending="结尾",
        hashtags=["#标签"],
        bgm_suggestion="BGM",
        duration_estimate="60秒",
        performance_score=0.85,
        views=10000,
        likes=1500,
        comments=200,
        shares=300,
        completion_rate=0.75,
        source="generated",
        category="food"
    )

    # 保存模拟脚本
    script_id = db.save_script(mock_script)

    # 更新性能指标
    db.update_performance_metrics(script_id, {
        'performance_score': 0.88,
        'views': 15000,
        'likes': 2500,
        'comments': 400,
        'shares': 600,
        'completion_rate': 0.82
    })

    print("已模拟更新脚本性能数据")
    print(f"脚本ID: {script_id}")
    print("性能指标已更新")

    # 演示5：A/B测试创建
    print("\n7. 演示5：A/B测试变体创建")
    print("-" * 40)

    ab_variants = agent.create_ab_test(
        topic="家常凉菜",
        style="教程",
        count=2
    )

    for variant in ab_variants:
        print(f"\n{variant['variant_id']}:")
        print(f"  标题: {variant['script'].title}")
        print(f"  钩子: {variant['script'].hook}")

    print("\n=== 演示完成 ===")
    print("\n使用说明:")
    print("1. 运行 python populate_knowledge_base.py 初始化市场数据")
    print("2. 运行 python demo.py 查看完整演示")
    print("3. 运行 python example_usage.py 查看使用示例")

if __name__ == "__main__":
    main()