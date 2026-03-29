#!/usr/bin/env python3
"""
快速开始 - 不需要API就能用
"""

import json
from knowledge_base.db import KnowledgeDatabase

def show_scripts():
    """展示知识库中的脚本"""
    db = KnowledgeDatabase()

    # 获取所有脚本
    scripts = db.get_scripts_by_category('food', limit=5)

    print("=== 知识库中的爆款脚本 ===\n")

    for i, script in enumerate(scripts, 1):
        print(f"=== 脚本 {i} ===")
        print(f"标题: {script.title}")
        print(f"钩子: {script.hook}")
        print("内容:")
        for j, content in enumerate(script.main_content, 1):
            print(f"  {j}. {content}")
        print(f"结尾: {script.ending}")
        print(f"标签: {', '.join(script.hashtags)}")
        print(f"播放量: {script.views:,}")
        print(f"点赞数: {script.likes:,}")
        print(f"完成率: {script.completion_rate:.1%}")
        print(f"表现评分: {script.performance_score:.2f}")
        print("-" * 50)

def suggest_topics():
    """推荐热门主题"""
    topics = [
        "宫保鸡丁",
        "红烧排骨",
        "蒸蛋羹",
        "凉拌黄瓜",
        "可乐鸡翅",
        "番茄炒蛋",
        "糖醋里脊",
        "麻婆豆腐",
        "口水鸡",
        "酸菜鱼"
    ]

    print("\n=== 热门美食主题推荐 ===")
    for i, topic in enumerate(topics, 1):
        print(f"{i:2d}. {topic}")

    print("\n=== 其他热门类别 ===")
    other_topics = [
        "早餐搭配",
        "收纳技巧",
        "省钱攻略",
        "健身教程",
        "化妆技巧",
        "旅行攻略"
    ]

    for i, topic in enumerate(other_topics, 1):
        print(f"   {i:2d}. {topic}")

if __name__ == "__main__":
    show_scripts()
    suggest_topics()