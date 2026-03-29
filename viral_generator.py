#!/usr/bin/env python3
"""
一句话生成爆款视频脚本
"""

import json
import re
from typing import Dict, List
from knowledge_base.db import KnowledgeDatabase, PatternRecord

class ViralGenerator:
    """爆款视频生成器"""

    def __init__(self):
        self.db = KnowledgeDatabase()
        self.load_viral_patterns()

    def load_viral_patterns(self):
        """加载爆款模式"""
        self.viral_patterns = {
            # 爆款钩子模式
            'hooks': {
                'curiosity': [
                    "你绝对想不到{topic}的真相是...",
                    "{topic}居然还有这种操作？",
                    "90%的人都不知道{topic}的秘密",
                    "为什么{topic}要这样做？答案震惊了！"
                ],
                'contrast': [
                    "普通{topic} vs 爆款{topic}",
                    "{price}元和{price2}元的{topic}区别有多大？",
                    "新手{topic} vs 大神{topic}"
                ],
                'emotion': [
                    "终于解决了{problem}的烦恼！",
                    "{topic}真的太太太好用了！",
                    "后悔没有早点知道{topic}！"
                ]
            },
            # 爆款结构模板
            'structures': {
                'problem_solution': [
                    "遇到什么问题",
                    "为什么会出现这个问题",
                    "怎么解决（重点）",
                    "效果展示"
                ],
                'before_after': [
                    "之前的样子",
                    "遇到的困难",
                    "改变的方法",
                    "惊人的结果"
                ],
                'secret_reveal': [
                    "大家以为的做法",
                    "真正的秘诀",
                    "具体步骤演示",
                    "效果对比"
                ]
            },
            # 爆款结尾模板
            'endings': {
                'interactive': [
                    "你学会了吗？评论区告诉我！",
                    "你觉得怎么样？评论区聊聊！",
                    "有什么问题？评论区问我！"
                ],
                'tease': [
                    "下期教你{next_topic}，记得关注！",
                    "这个技巧你绝对要用，关注我学更多！",
                    "想看{related_topic}的点赞！"
                ],
                'call_to_action': [
                    "赶紧试试吧！点赞收藏不迷路！",
                    "学会的点赞关注，转发给朋友！",
                    "收藏起来慢慢看，肯定用得上！"
                ]
            }
        }

    def generate_viral_script(self, user_input: str) -> Dict:
        """根据用户输入生成爆款脚本"""

        # 分析用户输入
        analysis = self.analyze_input(user_input)

        # 生成钩子
        hook = self.generate_hook(analysis)

        # 生成结构
        structure = self.generate_structure(analysis)

        # 生成内容
        content = self.generate_content(structure, analysis)

        # 生成结尾
        ending = self.generate_ending(analysis)

        # 生成标签
        hashtags = self.generate_hashtags(analysis)

        return {
            'title': self.generate_title(hook, analysis),
            'hook': hook,
            'main_content': content,
            'ending': ending,
            'hashtags': hashtags,
            'bgm_suggestion': self.get_bgm(analysis['category']),
            'duration_estimate': self.estimate_duration(len(content)),
            'viral_score': self.calculate_viral_score(analysis),
            'generation_reason': self.explain_why_viral(analysis, hook, structure)
        }

    def analyze_input(self, user_input: str) -> Dict:
        """分析用户输入"""

        # 基础分析
        analysis = {
            'original_input': user_input,
            'category': self.detect_category(user_input),
            'topic': self.extract_topic(user_input),
            'keywords': self.extract_keywords(user_input),
            'emotional_words': self.find_emotional_words(user_input),
            'has_problem': '问题' in user_input or '怎么' in user_input or '如何' in user_input,
            'has_comparison': 'vs' in user_input or '对比' in user_input or '区别' in user_input,
            'has_tutorial': '教程' in user_input or '方法' in user_input or '步骤' in user_input
        }

        # 分析情绪倾向
        if any(word in user_input for word in ['简单', '容易', '快速']):
            analysis['difficulty'] = 'easy'
        elif any(word in user_input for word in ['困难', '复杂', '麻烦']):
            analysis['difficulty'] = 'hard'
        else:
            analysis['difficulty'] = 'medium'

        return analysis

    def detect_category(self, text: str) -> str:
        """检测内容类别"""
        categories = {
            '美食': ['做饭', '菜', '美食', '菜谱', '烹饪', '吃', '食谱'],
            '生活': ['生活', '技巧', '妙招', '经验', '日常', '居家'],
            '美妆': ['化妆', '护肤', '美容', '彩妆', '美妆'],
            '健身': ['健身', '运动', '减肥', '锻炼', '瑜伽'],
            '科技': ['手机', '电脑', '软件', 'APP', '数码', '科技']
        }

        for category, keywords in categories.items():
            if any(keyword in text for keyword in keywords):
                return category

        return '其他'

    def extract_topic(self, text: str) -> str:
        """提取核心主题"""
        # 移除常见前缀
        text = re.sub(r'^.+?[：:]\s*', '', text)

        # 提取第一个名词短语
        patterns = [
            r'([^.！?]+(?:教程|方法|技巧|攻略|指南|秘诀))',
            r'([^.！?]+(?:怎么做|如何|怎么))',
            r'([^.！?]+)',
        ]

        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                topic = match.group(1).strip()
                return topic if len(topic) > 1 else text

        return text

    def generate_hook(self, analysis: Dict) -> str:
        """生成爆款钩子"""

        hooks = self.viral_patterns['hooks']

        # 根据分析选择钩子类型
        if analysis['has_problem']:
            return self.fill_template(hooks['curiosity'][0], analysis)
        elif analysis['has_comparison']:
            return self.fill_template(hooks['contrast'][0], analysis)
        elif '简单' in analysis['original_input']:
            return self.fill_template(hooks['emotion'][2], analysis)
        else:
            # 随机选择一个爆款钩子
            import random
            hook_type = random.choice(['curiosity', 'contrast', 'emotion'])
            template = random.choice(hooks[hook_type])
            return self.fill_template(template, analysis)

    def generate_structure(self, analysis: Dict) -> List[str]:
        """生成爆款结构"""

        structures = self.viral_patterns['structures']

        if analysis['has_problem']:
            return structures['problem_solution']
        elif analysis['has_tutorial']:
            return structures['secret_reveal']
        else:
            return structures['before_after']

    def generate_content(self, structure: List[str], analysis: Dict) -> List[str]:
        """生成具体内容"""

        content = []

        for step in structure:
            # 这里简化处理，实际应该根据具体内容生成
            if "问题" in step:
                content.append(f"【痛点展示】{analysis['topic']}最让人头疼的问题")
            elif "解决" in step or "方法" in step:
                content.append(f"【核心步骤】详细展示{analysis['topic']}的正确做法")
            elif "效果" in step:
                content.append(f"【结果展示】最终效果惊人，观众惊呆了")
            else:
                content.append(f"【{step}】生动展示{step}的过程")

        return content

    def generate_ending(self, analysis: Dict) -> str:
        """生成爆款结尾"""

        endings = self.viral_patterns['endings']
        import random

        # 根据内容类型选择结尾
        if analysis['has_tutorial']:
            return random.choice(endings['interactive'])
        else:
            return random.choice(endings['call_to_action'])

    def generate_hashtags(self, analysis: Dict) -> List[str]:
        """生成爆款标签"""

        base_tags = {
            '美食': ['#美食教程', '#家常菜', '#美食分享', '#厨房技巧', '#吃货'],
            '生活': ['#生活技巧', '#生活妙招', '#居家经验', '#生活分享', '#小窍门'],
            '美妆': ['#美妆教程', '#护肤技巧', '#化妆', '#美妆分享', '#变美'],
            '健身': ['#健身教程', '#减肥', '#运动', '#健身分享', '#健康生活'],
            '科技': ['#数码', '#科技', '#手机技巧', '#软件教程', '#数码产品']
        }

        # 基础标签
        tags = base_tags.get(analysis['category'], ['#生活技巧', '#经验分享'])

        # 添加热门话题
        tags.extend(['#爆款', '#热门', '#推荐', '#必看'])

        return tags[:6]  # 限制6个标签

    def generate_title(self, hook: str, analysis: Dict) -> str:
        """生成爆款标题"""

        # 从钩子提取核心
        core = hook.split('！')[0] if '！' in hook else hook.split('。')[0]

        # 添加热门词
        hot_words = ['教程', '秘诀', '技巧', '方法', '攻略', '指南']
        hot_word = random.choice(hot_words)

        return f"{core}【{hot_word}教程】"

    def get_bgm(self, category: str) -> str:
        """获取BGM建议"""

        bgms = {
            '美食': '轻快节奏的美食音乐',
            '生活': '温馨轻松的生活音乐',
            '美妆': '时尚潮流的音乐',
            '健身': '动感节奏的健身音乐',
            '科技': '科技感强的电子音乐'
        }

        return bgms.get(category, '抖音热门BGM')

    def estimate_duration(self, content_length: int) -> str:
        """估算视频时长"""
        if content_length <= 3:
            return "30秒"
        elif content_length <= 5:
            return "60秒"
        else:
            return "90秒"

    def calculate_viral_score(self, analysis: Dict) -> float:
        """计算爆款指数"""
        score = 0.5

        # 情绪词加分
        score += len(analysis['emotional_words']) * 0.1

        # 有问题加分
        if analysis['has_problem']:
            score += 0.1

        # 有对比加分
        if analysis['has_comparison']:
            score += 0.1

        # 简单教程加分
        if analysis['difficulty'] == 'easy':
            score += 0.1

        return min(score, 1.0)

    def explain_why_viral(self, analysis: Dict, hook: str, structure: List[str]) -> str:
        """解释为什么能火"""

        reasons = []

        if analysis['has_problem']:
            reasons.append("✅ 解决用户痛点，实用性强")

        if analysis['has_comparison']:
            reasons.append("✅ 对比内容，好奇心强")

        if '！' in hook:
            reasons.append("✅ 情绪化钩子，吸引眼球")

        if analysis['difficulty'] == 'easy':
            reasons.append("✅ 操作简单，容易模仿")

        reasons.append("✅ 使用爆款结构，节奏紧凑")

        return "；".join(reasons)

    def fill_template(self, template: str, analysis: Dict) -> str:
        """填充模板"""
        result = template

        # 替换主题
        if '{topic}' in result:
            result = result.replace('{topic}', analysis['topic'])

        # 替换价格
        if '{price}' in result:
            result = result.replace('{price}', '9.9')

        if '{price2}' in result:
            result = result.replace('{price2}', '99')

        # 替换下期内容
        if '{next_topic}' in result:
            next_topics = ['更多技巧', '进阶教程', '高级方法']
            result = result.replace('{next_topic}', random.choice(next_topics))

        return result

def main():
    """主函数"""
    print("=== 一句话生成爆款视频脚本 ===\n")

    # 初始化生成器
    generator = ViralGenerator()

    # 用户输入
    user_input = input("请输入一句话（如：怎么快速学会宫保鸡丁）：")

    if not user_input:
        print("请输入内容！")
        return

    # 生成爆款脚本
    print("\n🔥 正在生成爆款脚本...\n")

    result = generator.generate_viral_script(user_input)

    # 显示结果
    print("🎬 【爆款脚本生成成功！】")
    print(f"📈 爆款指数: {result['viral_score']:.1%}")
    print(f"⏱️ 预估时长: {result['duration_estimate']}")
    print("\n" + "="*50)

    print(f"📺 标题: {result['title']}")
    print(f"🎯 钩子: {result['hook']}")
    print("\n📝 内容:")
    for i, content in enumerate(result['main_content'], 1):
        print(f"  {i}. {content}")

    print(f"\n💬 结尾: {result['ending']}")
    print(f"\n🏷️ 标签: {', '.join(result['hashtags'])}")
    print(f"\n🎵 BGM: {result['bgm_suggestion']}")
    print("\n💡 爆款原因:")
    print(result['generation_reason'])

    # 询问是否保存
    save = input("\n是否保存到文件？(y/n): ")
    if save.lower() == 'y':
        filename = f"viral_script_{int(time.time())}.json"
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        print(f"✅ 已保存到: {filename}")

if __name__ == "__main__":
    import time
    main()