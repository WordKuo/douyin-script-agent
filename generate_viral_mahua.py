#!/usr/bin/env python3
"""
生成"30年老店卖麻花"爆款脚本
"""

def generate_mahua_script():
    """专门为30年老店麻花生成的爆款脚本"""

    script = {
        'title': "30年老店的手工麻花，每天排队500人！",
        'hook': "为什么这家麻花要排队3小时？老板的秘密竟然是这个！",
        'main_content': [
            "【镜头1】清晨5点，老板已经和面了",
            "【镜头2】三代传承的秘制配方，从不外传",
            "【镜头3】纯手工制作，一根一根拧出来的",
            "【镜头4】现炸现卖，香气飘满一条街",
            "【镜头5】30年不变的口味，吃了还想吃"
        ],
        'ending': "这家店就在XX路XX号，想尝尝的赶紧去，晚了就卖光了！",
        'hashtags': ['#美食探店', '#老字号', '#手工美食', '#非遗传承', '#本地美食', '#排队美食'],
        'bgm_suggestion': "温馨怀旧的传统音乐",
        'duration_estimate': "60秒",
        'viral_score': 0.95,
        'secret_tips': [
            "凌晨5点开始制作，保证新鲜",
            "秘制香料配方，30年不变",
            "纯手工制作，机器做不出那个味",
            "现炸现卖，带纸盒装着不软"
        ],
        'hook_variants': [
            "30年老店的麻花，为什么那么多人排队？",
            "这家麻花店开了30年，老板说现在才敢说秘密！",
            "排队3小时就为买这个麻花，值吗？"
        ],
        'ending_variants': [
            "地址在评论区，想去的记得早点去！",
            "这家店真的不容易，支持老字号！",
            "吃过都说好，你还不来试试？"
        ],
        'title_variants': [
            "30年老店的手工麻花，绝了！",
            "排队3小时的麻花，到底有多好吃？",
            "老板偷偷告诉我：30年麻花的秘密"
        ]
    }

    return script

def print_script():
    """打印脚本内容"""

    script = generate_mahua_script()

    print("=== 🎬 30年老店麻花爆款脚本 ===\n")

    print(f"📈 爆款指数: {script['viral_score']:.1%}")
    print(f"⏱️ 预估时长: {script['duration_estimate']}")
    print("\n" + "="*60)

    print("\n📺 【标题选项】:")
    for i, title in enumerate(script['title_variants'], 1):
        print(f"  {i}. {title}")

    print(f"\n🎯 【推荐钩子】: {script['hook']}")
    print("\n📝 【脚本内容】:")
    for i, content in enumerate(script['main_content'], 1):
        print(f"  {i}. {content}")

    print(f"\n💬 【推荐结尾】: {script['ending']}")

    print(f"\n🏷️ 【热门标签】: {', '.join(script['hashtags'])}")
    print(f"\n🎵 【BGM建议】: {script['bgm_suggestion']}")

    print("\n🔥 【爆款技巧】:")
    for tip in script['secret_tips']:
        print(f"  • {tip}")

    print("\n💡 【其他钩子选项】:")
    for variant in script['hook_variants']:
        print(f"  → {variant}")

    print("\n💬 【其他结尾选项】:")
    for variant in script['ending_variants']:
        print(f"  → {variant}")

    print("\n" + "="*60)
    print("✅ 脚本生成完成！")
    print("\n拍摄建议:")
    print("1. 早上5点拍制作过程，突出凌晨开工")
    print("2. 拍排队人群，展示火爆程度")
    print("3. 特写麻花的金黄酥脆")
    print("4. 顾客试吃的满足表情")
    print("5. 最后展示店铺地址和招牌")

if __name__ == "__main__":
    print_script()