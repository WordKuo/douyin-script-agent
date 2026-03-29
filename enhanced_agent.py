import json
import os
from typing import List, Dict, Optional, Any
from dataclasses import dataclass, asdict

from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import SystemMessage, HumanMessage

from models import VideoScript
from prompts import SCRIPT_GENERATOR_PROMPT
from knowledge_base import (
    KnowledgeDatabase,
    ScriptRecord,
    PatternRecord,
    PerformanceAnalyzer,
    PatternExtractor
)
from knowledge_base.config import KNOWLEDGE_WEIGHTS, SUCCESS_PATTERNS
from knowledge_base.utils import (
    clean_text,
    validate_script_format,
    format_script_for_output,
    generate_variants
)

load_dotenv()

@dataclass
class KnowledgeContext:
    """知识上下文数据类"""
    top_patterns: Dict[str, List[PatternRecord]]
    trending_keywords: List[str]
    successful_templates: List[Dict]
    category_stats: Dict[str, Any]

class EnhancedDouyinScriptAgent:
    """增强版抖音脚本智能代理 - 集成市场验证的知识库"""

    def __init__(self, db_path: str = None):
        # 初始化LLM
        api_key = os.getenv("ANTHROPIC_API_KEY")
        base_url = os.getenv("ANTHROPIC_BASE_URL")
        model_name = os.getenv("MODEL_NAME", "glm-4.5-air")

        if not api_key:
            raise ValueError("请在 .env 文件中设置 ANTHROPIC_API_KEY")

        kwargs = {"api_key": api_key, "model": model_name}
        if base_url:
            kwargs["base_url"] = base_url

        self.llm = ChatAnthropic(**kwargs, temperature=0.8)

        # 初始化知识库
        self.db = KnowledgeDatabase(db_path)
        self.analyzer = PerformanceAnalyzer(self.db)
        self.pattern_extractor = PatternExtractor(self.db)

        # 初始化提示模板
        self.prompt = self._create_enhanced_prompt_template()
        self.chain = self.prompt | self.llm | StrOutputParser()

        # 加载市场验证数据
        self._load_market_data()

    def _create_enhanced_prompt_template(self) -> ChatPromptTemplate:
        """创建增强的提示模板"""
        template = """你是一位顶级的抖音短视频脚本编剧，专精美食领域。你深谙抖音爆款视频的流量密码，
熟悉各种爆款结构（如：反转式、悬念式、教程式、挑战式、猎奇式等）。

## 市场验证知识库
### 顶级钩子模式
{hook_patterns}

### 成功结构模板
{structure_templates}

### 高效结尾模式
{ending_patterns}

### 热门关键词
{trending_keywords}

### 类别表现统计
{category_stats}

## 你的技能
- 精通抖音美食赛道的热门内容和用户偏好
- 擅长制造黄金前3秒钩子，提高完播率
- 擅长设计互动结尾，提升点赞评论转发率
- 懂节奏感，知道什么时候该快什么时候该慢
- 精通文案的口语化表达，接地气、有感染力
- 基于市场数据优化脚本表现

## 用户需求
主题：{topic}
风格：{style}
时长：{duration}

## 输出要求
请严格按照以下 JSON 格式输出脚本（不要输出其他内容）。

重要规则：
1. main_content 必须是字符串数组，每个元素只写文案内容本身，不要写「分镜1：」这样的前缀标签
2. 字符串值内部如需引用，请使用「」或『』，严禁在字符串内使用半角双引号 "
3. 不要在 key 和 value 之间插入换行
4. 优先使用上述市场验证的模式和关键词

{{
    "title": "视频标题（要有冲击力，结合热门关键词）",
    "hook": "前3秒钩子文案（参考顶级钩子模式）",
    "main_content": [
        "镜头1描述",
        "镜头2描述",
        "镜头3描述"
    ],
    "ending": "结尾互动引导（参考高效结尾模式）",
    "hashtags": ["#热门标签1", "#热门标签2", "#垂类标签"],
    "bgm_suggestion": "BGM风格建议",
    "duration_estimate": "预估时长如30秒",
    "knowledge_score": "基于知识库的评分（0-1之间）"
}}

## 爆款技巧提醒
1. 标题要有冲击力或悬念感，结合热门关键词
2. 前3秒必须抓住眼球，使用验证有效的钩子模式
3. 内容节奏要紧凑，参考成功结构模板
4. 结尾要有明确的互动引导（CTA）
5. 话题标签选择当前热门标签+垂类标签组合
6. 基于市场数据优化每个环节的表现

{history}
"""

        return ChatPromptTemplate.from_template(template,
                                               template_format="f-string",
                                               partial_variables={
                                                   "history": MessagesPlaceholder(variable_name="history")
                                               })

    def _load_market_data(self):
        """加载市场验证数据"""
        try:
            # 加载成功模式
            self.market_patterns = {
                'hooks': self.db.get_top_patterns('hook', 'general', 5),
                'endings': self.db.get_top_patterns('ending', 'general', 5),
                'structures': self.db.get_top_patterns('structure', 'general', 3)
            }

            # 加载热门关键词
            self.trending_keywords = [t.keyword for t in self.db.get_trending_keywords(limit=10)]

            # 加载类别统计
            self.category_stats = self._calculate_category_stats()

        except Exception as e:
            print(f"加载市场数据时出错: {e}")
            self.market_patterns = {'hooks': [], 'endings': [], 'structures': []}
            self.trending_keywords = []
            self.category_stats = {}

    def _calculate_category_stats(self) -> Dict[str, Any]:
        """计算类别表现统计"""
        stats = {}

        # 这里可以从数据库中获取各类别的平均表现
        # 暂时使用默认值
        stats.update({
            'food': {
                'avg_performance': 0.75,
                'avg_engagement': 0.12,
                'popular_styles': ['教程', '测评', '探店']
            },
            'lifestyle': {
                'avg_performance': 0.68,
                'avg_engagement': 0.10,
                'popular_styles': ['分享', '技巧', '推荐']
            },
            'entertainment': {
                'avg_performance': 0.82,
                'avg_engagement': 0.15,
                'popular_styles': ['搞笑', '剧情', '挑战']
            }
        })

        return stats

    def get_knowledge_context(self, topic: str, style: str) -> KnowledgeContext:
        """获取知识上下文"""
        # 获取相关模式
        top_patterns = {
            'hooks': self.market_patterns['hooks'][:3],
            'endings': self.market_patterns['endings'][:3],
            'structures': self.market_patterns['structures'][:2]
        }

        # 获取相关趋势关键词
        relevant_keywords = [kw for kw in self.trending_keywords
                           if topic.lower() in kw.lower() or style.lower() in kw.lower()]

        # 获取成功的模板
        successful_scripts = self.db.get_scripts_by_category(
            self._map_style_to_category(style),
            limit=5
        )

        # 转换为字典格式
        successful_templates = []
        for script in successful_scripts:
            successful_templates.append({
                'title': script.title,
                'hook': script.hook,
                'style': script.style,
                'performance_score': script.performance_score
            })

        # 获取类别统计
        category = self._map_style_to_category(style)
        category_stats = self.category_stats.get(category, {})

        return KnowledgeContext(
            top_patterns=top_patterns,
            trending_keywords=relevant_keywords[:5],
            successful_templates=successful_templates,
            category_stats=category_stats
        )

    def _map_style_to_category(self, style: str) -> str:
        """将风格映射到类别"""
        style_mapping = {
            '菜谱教程': 'food',
            '美食测评': 'food',
            '探店打卡': 'food',
            '猎奇试吃': 'food',
            '吃播分享': 'food',
            '厨房技巧': 'food',
            '食材科普': 'food',
            '创意摆盘': 'food',
            '生活技巧': 'lifestyle',
            '好物推荐': 'lifestyle',
            '经验分享': 'lifestyle',
            '搞笑': 'entertainment',
            '剧情': 'entertainment',
            '挑战': 'entertainment'
        }
        return style_mapping.get(style, 'general')

    def generate_with_knowledge(self,
                              topic: str,
                              style: str = "菜谱教程",
                              duration: str = "30-60秒") -> VideoScript:
        """使用知识库生成脚本"""

        # 获取知识上下文
        knowledge_context = self.get_knowledge_context(topic, style)

        # 构建提示变量
        prompt_vars = {
            'topic': topic,
            'style': style,
            'duration': duration,
            'hook_patterns': '\n'.join([
                f"{i+1}. {p.pattern_content} (效果分: {p.effectiveness_score:.2f})"
                for i, p in enumerate(knowledge_context.top_patterns['hooks'])
            ]),
            'structure_templates': '\n'.join([
                f"{i+1}. {p.pattern_content}"
                for i, p in enumerate(knowledge_context.top_patterns['structures'])
            ]),
            'ending_patterns': '\n'.join([
                f"{i+1}. {p.pattern_content} (效果分: {p.effectiveness_score:.2f})"
                for i, p in enumerate(knowledge_context.top_patterns['endings'])
            ]),
            'trending_keywords': ', '.join(knowledge_context.trending_keywords),
            'category_stats': json.dumps(knowledge_context.category_stats, ensure_ascii=False)
        }

        # 生成脚本
        result = self.chain.invoke(prompt_vars)

        # 解析JSON
        cleaned = self._extract_json(result)
        data = json.loads(cleaned)

        # 保存到知识库
        script_record = self._save_to_knowledge_base(data, 'generated')

        return VideoScript(**data)

    def generate_multiple_with_knowledge(self,
                                        topic: str,
                                        count: int = 3,
                                        **kwargs) -> List[VideoScript]:
        """生成多个基于知识库的脚本变体"""
        scripts = []

        # 生成主版本
        main_script = self.generate_with_knowledge(topic, **kwargs)
        scripts.append(main_script)

        # 生成变体
        if count > 1:
            # 获取知识上下文
            knowledge_context = self.get_knowledge_context(topic, kwargs.get('style', '菜谱教程'))

            for i in range(1, count):
                # 基于主脚本生成变体
                prompt_vars = {
                    'topic': topic,
                    'style': kwargs.get('style', '菜谱教程'),
                    'duration': kwargs.get('duration', '30-60秒'),
                    'hook_patterns': '\n'.join([
                        f"{i+1}. {p.pattern_content}"
                        for i, p in enumerate(knowledge_context.top_patterns['hooks'])
                    ]),
                    'structure_templates': '\n'.join([
                        f"{i+1}. {p.pattern_content}"
                        for i, p in enumerate(knowledge_context.top_patterns['structures'])
                    ]),
                    'ending_patterns': '\n'.join([
                        f"{i+1}. {p.pattern_content}"
                        for i, p in enumerate(knowledge_context.top_patterns['endings'])
                    ]),
                    'trending_keywords': ', '.join(knowledge_context.trending_keywords),
                    'category_stats': json.dumps(knowledge_context.category_stats, ensure_ascii=False)
                }

                # 生成变体
                result = self.chain.invoke(prompt_vars)
                cleaned = self._extract_json(result)
                data = json.loads(cleaned)

                script = VideoScript(**data)
                scripts.append(script)

        return scripts

    def analyze_performance(self, script: VideoScript) -> Dict[str, Any]:
        """分析脚本性能"""
        # 将VideoScript转换为ScriptRecord
        script_record = self._script_to_record(script, 'analysis')

        # 生成性能报告
        return self.analyzer.generate_performance_report(script_record.id)

    def create_ab_test(self, topic: str, style: str, count: int = 2) -> List[Dict[str, Any]]:
        """创建A/B测试变体"""
        variants = generate_variants(
            {
                'title': topic,
                'hook': '',
                'main_content': [],
                'ending': '',
                'hashtags': []
            },
            count
        )

        test_variants = []
        for variant in variants:
            script = self.generate_with_knowledge(
                topic=topic,
                style=style,
                duration=variant.get('duration', '30-60秒')
            )

            test_variants.append({
                'variant_id': variant['variant_id'],
                'script': script,
                'metrics': {
                    'views': 0,
                    'likes': 0,
                    'comments': 0,
                    'shares': 0,
                    'completion_rate': 0.0
                }
            })

        return test_variants

    def _save_to_knowledge_base(self, script_data: Dict, source: str) -> ScriptRecord:
        """保存脚本到知识库"""
        script_record = ScriptRecord(
            id=0,  # 由数据库自动分配
            title=script_data['title'],
            hook=script_data['hook'],
            style=script_data.get('style', 'general'),
            main_content=script_data['main_content'],
            ending=script_data['ending'],
            hashtags=script_data['hashtags'],
            bgm_suggestion=script_data.get('bgm_suggestion', ''),
            duration_estimate=script_data.get('duration_estimate', '30秒'),
            performance_score=float(script_data.get('knowledge_score', 0.5)),
            source=source,
            category=self._map_style_to_category(script_data.get('style', 'general'))
        )

        return self.db.save_script(script_record)

    def _script_to_record(self, script: VideoScript, source: str) -> ScriptRecord:
        """将VideoScript转换为ScriptRecord"""
        return ScriptRecord(
            id=0,
            title=script.title,
            hook=script.hook,
            style='general',
            main_content=script.main_content,
            ending=script.ending,
            hashtags=script.hashtags,
            bgm_suggestion=script.bgm_suggestion,
            duration_estimate=script.duration_estimate,
            performance_score=0.0,
            source=source,
            category='general'
        )

    @staticmethod
    def _extract_json(text: str) -> str:
        """从LLM输出中提取JSON"""
        import re

        # 优先匹配markdown代码块中的JSON
        m = re.search(r'```(?:json)?\s*(\{[\s\S]*?\})\s*```', text)
        if m:
            raw = m.group(1)
        else:
            # 用花括号平衡匹配
            start = text.find('{')
            if start == -1:
                raise ValueError(f"无法从模型输出中提取 JSON:\n{text}")

            depth = 0
            end = start
            for i in range(start, len(text)):
                if text[i] == '{':
                    depth += 1
                elif text[i] == '}':
                    depth -= 1
                    if depth == 0:
                        end = i + 1
                        break

            raw = text[start:end]

        return raw

    def update_knowledge_with_performance(self, script_id: int, metrics: Dict[str, Any]):
        """根据实际表现更新知识库"""
        self.db.update_performance_metrics(script_id, metrics)

        # 如果表现良好，可以提取为模式
        if metrics.get('performance_score', 0) > 0.8:
            # 重新加载市场数据
            self._load_market_data()