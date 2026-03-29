import json
import re
from typing import List, Dict, Tuple
from collections import Counter
from .db import PatternRecord, KnowledgeDatabase

class PatternExtractor:
    """模式提取器 - 从成功脚本中提取可重用的模式"""

    def __init__(self, db: KnowledgeDatabase):
        self.db = db

    def extract_hook_patterns(self, scripts: List[Dict]) -> List[PatternRecord]:
        """提取钩子模式"""
        patterns = []

        # 分析钩子长度和结构
        hook_lengths = []
        hook_structures = []

        for script in scripts:
            hook = script.get('hook', '')
            if hook:
                hook_lengths.append(len(hook))

                # 分析钩子结构
                if '?' in hook:
                    hook_structures.append('question')
                elif '！' in hook or '!' in hook:
                    hook_structures.append('exclamation')
                elif '...' in hook:
                    hook_structures.append('suspense')
                elif '🔥' in hook or '💥' in hook:
                    hook_structures.append('emotional')
                else:
                    hook_structures.append('statement')

        # 找出最常见的钩子长度
        optimal_length = Counter(hook_lengths).most_common(1)[0][0] if hook_lengths else 15

        # 创建钩子模式
        question_pattern = PatternRecord(
            pattern_type='hook',
            pattern_content='疑问式开头：提出引人思考的问题',
            category='general',
            effectiveness_score=0.85,
            usage_count=hook_structures.count('question'),
            examples=[
                "你知道为什么这家店要排队3小时吗？",
                "这个做法真的能让皮肤变好吗？"
            ]
        )

        exclamation_pattern = PatternRecord(
            pattern_type='hook',
            pattern_content='感叹式开头：表达强烈情绪',
            category='general',
            effectiveness_score=0.80,
            usage_count=hook_structures.count('exclamation'),
            examples=[
                "这家店真的太绝了！",
                "震惊！这种做法居然能成功！"
            ]
        )

        return [question_pattern, exclamation_pattern]

    def extract_ending_patterns(self, scripts: List[Dict]) -> List[PatternRecord]:
        """提取结尾模式"""
        patterns = []

        ending_types = []
        for script in scripts:
            ending = script.get('ending', '')
            if ending:
                if '点赞' in ending and '关注' in ending:
                    ending_types.append('call_to_action')
                elif '评论区' in ending or '留言' in ending:
                    ending_types.append('comment_prompt')
                elif '试过' in ending or '体验' in ending:
                    ending_types.append('experience_share')
                else:
                    ending_types.append('simple_close')

        # 创建结尾模式
        cta_pattern = PatternRecord(
            pattern_type='ending',
            pattern_content='行动号召：明确引导用户点赞关注',
            category='general',
            effectiveness_score=0.90,
            usage_count=ending_types.count('call_to_action'),
            examples=[
                "喜欢的话别忘了点赞关注，下期更精彩！",
                "赶紧试试吧！记得点赞收藏，关注我哦！"
            ]
        )

        comment_pattern = PatternRecord(
            pattern_type='ending',
            pattern_content='评论引导：鼓励用户互动',
            category='general',
            effectiveness_score=0.75,
            usage_count=ending_types.count('comment_prompt'),
            examples=[
                "你们有没有试过？评论区告诉我你的想法！",
                "你们觉得怎么样？欢迎在评论区交流！"
            ]
        )

        return [cta_pattern, comment_pattern]

    def extract_structure_patterns(self, scripts: List[Dict]) -> List[PatternRecord]:
        """提取结构模式"""
        patterns = []

        # 分析内容长度分布
        content_lengths = []
        for script in scripts:
            main_content = script.get('main_content', [])
            total_chars = sum(len(content) for content in main_content)
            content_lengths.append(total_chars)

        # 找出最优内容长度
        optimal_length = Counter(content_lengths).most_common(1)[0][0] if content_lengths else 200

        # 创建结构模式
        three_part_structure = PatternRecord(
            pattern_type='structure',
            pattern_content='三段式结构：开场-发展-高潮',
            category='general',
            effectiveness_score=0.88,
            usage_count=len([s for s in scripts if len(s.get('main_content', [])) == 3]),
            examples=[
                "开头吸引注意，中间展开内容，结尾留下悬念"
            ]
        )

        quick_cut_structure = PatternRecord(
            pattern_type='structure',
            pattern_content='快速剪辑：15-30秒节奏紧凑',
            category='general',
            effectiveness_score=0.82,
            usage_count=len([s for s in scripts if len(s.get('main_content', [])) >= 4]),
            examples=[
                "每2-3秒一个镜头，保持观众注意力"
            ]
        )

        return [three_part_structure, quick_cut_structure]

    def extract_hashtag_patterns(self, scripts: List[Dict]) -> List[PatternRecord]:
        """提取标签模式"""
        patterns = []

        # 收集所有标签并统计频率
        all_hashtags = []
        for script in scripts:
            hashtags = script.get('hashtags', [])
            all_hashtags.extend(hashtags)

        hashtag_counter = Counter(all_hashtags)

        # 创建标签模式
        trending_hashtags = PatternRecord(
            pattern_type='hashtag',
            pattern_content='热门话题标签：结合当前流行趋势',
            category='general',
            effectiveness_score=0.85,
            usage_count=len(hashtag_counter.most_common(5)),
            examples=[
                "#美食探店", "#美食教程", "#美食分享"
            ]
        )

        niche_hashtags = PatternRecord(
            pattern_type='hashtag',
            pattern_content='垂类标签：精准定位目标受众',
            category='general',
            effectiveness_score=0.75,
            usage_count=len([tag for tag in all_hashtags if len(tag.split('#')) > 2]),
            examples=[
                "#家常菜教程", "#快手小炒", "#健康饮食"
            ]
        )

        return [trending_hashtags, niche_hashtags]

    def extract_all_patterns(self, scripts: List[Dict]) -> Dict[str, List[PatternRecord]]:
        """提取所有模式"""
        all_patterns = {
            'hooks': self.extract_hook_patterns(scripts),
            'endings': self.extract_ending_patterns(scripts),
            'structures': self.extract_structure_patterns(scripts),
            'hashtags': self.extract_hashtag_patterns(scripts)
        }

        # 保存到数据库
        for pattern_type, patterns in all_patterns.items():
            for pattern in patterns:
                self.db.save_pattern(pattern)

        return all_patterns

    def analyze_script_effectiveness(self, script: Dict) -> float:
        """分析脚本效果评分"""
        score = 0.0

        # 钩子效果
        hook = script.get('hook', '')
        if hook:
            if len(hook) >= 10 and len(hook) <= 30:
                score += 0.2
            if '?' in hook or '！' in hook:
                score += 0.1

        # 内容结构
        main_content = script.get('main_content', [])
        if 3 <= len(main_content) <= 6:
            score += 0.2

        # 结尾引导
        ending = script.get('ending', '')
        if any(keyword in ending for keyword in ['点赞', '关注', '评论']):
            score += 0.2

        # 标签策略
        hashtags = script.get('hashtags', [])
        if len(hashtags) >= 3 and len(hashtags) <= 8:
            score += 0.1

        # 时长预估
        duration = script.get('duration_estimate', '')
        if '30' in duration or '60' in duration:
            score += 0.1

        # 标题吸引力
        title = script.get('title', '')
        if len(title) >= 10 and len(title) <= 40:
            if any(keyword in title for keyword in ['揭秘', '教程', '挑战', '测评']):
                score += 0.2

        return min(score, 1.0)