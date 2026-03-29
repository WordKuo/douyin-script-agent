import json
from typing import List, Dict, Tuple, Any
from collections import Counter
from datetime import datetime, timedelta
import statistics

from .db import KnowledgeDatabase, ScriptRecord, TrendRecord

class PerformanceAnalyzer:
    """性能分析器 - 分析脚本表现和趋势"""

    def __init__(self, db: KnowledgeDatabase):
        self.db = db

    def calculate_engagement_rate(self, script: ScriptRecord) -> float:
        """计算互动率 (likes + comments + shares) / views"""
        if script.views == 0:
            return 0.0

        total_engagement = script.likes + script.comments + script.shares
        return total_engagement / script.views

    def calculate_completion_score(self, script: ScriptRecord) -> float:
        """计算完成率评分"""
        if script.views == 0:
            return 0.0

        # 基于完成率和互动率的综合评分
        completion_factor = script.completion_rate
        engagement_factor = self.calculate_engagement_rate(script)

        return 0.6 * completion_factor + 0.4 * engagement_factor

    def analyze_style_performance(self, style: str, time_range: int = 30) -> Dict[str, Any]:
        """分析特定风格的表现"""
        # 获取指定时间范围内的脚本
        from datetime import datetime, timedelta

        cutoff_date = datetime.now() - timedelta(days=time_range)

        with self.db.db_path as conn:
            # 这里需要添加时间范围查询逻辑
            # 暂时使用简化版本
            pass

        return {
            'style': style,
            'average_score': 0.0,
            'total_views': 0,
            'engagement_rate': 0.0,
            'completion_rate': 0.0
        }

    def get_content_trends(self, category: str = None, limit: int = 10) -> List[Dict]:
        """获取内容趋势分析"""
        trending_keywords = self.db.get_trending_keywords(category, limit)

        trends = []
        for trend in trending_keywords:
            trends.append({
                'keyword': trend.keyword,
                'trend_score': trend.trend_score,
                'growth_rate': trend.growth_rate,
                'category': trend.category,
                'peak_date': trend.peak_date
            })

        return trends

    def generate_performance_report(self, script_id: int) -> Dict[str, Any]:
        """生成脚本性能报告"""
        # 获取脚本数据
        scripts = self.db.get_scripts_by_category('all', limit=100)
        target_script = None

        for script in scripts:
            if script.id == script_id:
                target_script = script
                break

        if not target_script:
            return {'error': 'Script not found'}

        # 计算各项指标
        engagement_rate = self.calculate_engagement_rate(target_script)
        completion_score = self.calculate_completion_score(target_script)

        # 获取同类型脚本的平均表现
        similar_scripts = self.db.get_scripts_by_category(target_script.category, limit=20)
        avg_score = statistics.mean([s.performance_score for s in similar_scripts]) if similar_scripts else 0

        # 分析优势和劣势
        strengths = []
        weaknesses = []

        if target_script.performance_score > avg_score:
            strengths.append("表现优于同类平均")
        else:
            weaknesses.append("表现低于同类平均")

        if engagement_rate > 0.1:  # 10%以上的互动率
            strengths.append("互动率表现优秀")
        elif engagement_rate < 0.05:  # 5%以下的互动率
            weaknesses.append("互动率有待提升")

        if target_script.completion_rate > 0.6:  # 60%以上的完成率
            strengths.append("内容完成度高")
        elif target_script.completion_rate < 0.4:  # 40%以下的完成率
            weaknesses.append("完成率需要改善")

        return {
            'script_id': script_id,
            'title': target_script.title,
            'performance_score': target_script.performance_score,
            'engagement_rate': round(engagement_rate * 100, 2),
            'completion_rate': round(target_script.completion_rate * 100, 2),
            'views': target_script.views,
            'likes': target_script.likes,
            'comments': target_script.comments,
            'shares': target_script.shares,
            'category': target_script.category,
            'style': target_script.style,
            'average_score': avg_score,
            'strengths': strengths,
            'weaknesses': weaknesses,
            'recommendations': self._generate_recommendations(target_script, similar_scripts)
        }

    def _generate_recommendations(self, target_script: ScriptRecord, similar_scripts: List[ScriptRecord]) -> List[str]:
        """生成改进建议"""
        recommendations = []

        # 基于相似脚本的比较
        if similar_scripts:
            avg_hooks = len([s.hook for s in similar_scripts])
            target_hooks = len(target_script.hook.split())

            if target_hooks > avg_hooks:
                recommendations.append("钩子偏长，建议适当精简")
            elif target_hooks < avg_hooks:
                recommendations.append("钩子偏短，可以增加更多细节")

        # 基于标签数量
        if len(target_script.hashtags) < 3:
            recommendations.append("建议增加相关话题标签")
        elif len(target_script.hashtags) > 8:
            recommendations.append("标签过多，建议精选3-5个核心标签")

        # 基于BGM建议
        if not target_script.bgm_suggestion:
            recommendations.append("建议添加BGM风格建议")

        return recommendations

    def ab_test_analysis(self, test_results: List[Dict[str, Any]]) -> Dict[str, Any]:
        """A/B测试分析"""
        if not test_results:
            return {'error': 'No test results provided'}

        variant_a_results = [r for r in test_results if r['variant'] == 'A']
        variant_b_results = [r for r in test_results if r['variant'] == 'B']

        def calculate_avg_metrics(results):
            if not results:
                return {}

            avg_views = statistics.mean([r.get('views', 0) for r in results])
            avg_engagement = statistics.mean([
                (r.get('likes', 0) + r.get('comments', 0) + r.get('shares', 0)) /
                max(r.get('views', 1), 1)
                for r in results
            ])

            return {
                'avg_views': avg_views,
                'avg_engagement': avg_engagement,
                'sample_size': len(results)
            }

        metrics_a = calculate_avg_metrics(variant_a_results)
        metrics_b = calculate_avg_metrics(variant_b_results)

        # 计算提升百分比
        improvement = {}
        for metric in ['avg_views', 'avg_engagement']:
            if metrics_a.get(metric) and metrics_b.get(metric):
                improvement[metric] = round(
                    ((metrics_b[metric] - metrics_a[metric]) / metrics_a[metric]) * 100, 2
                )

        winner = 'B' if metrics_b.get('avg_engagement', 0) > metrics_a.get('avg_engagement', 0) else 'A'

        return {
            'variant_a_metrics': metrics_a,
            'variant_b_metrics': metrics_b,
            'improvement': improvement,
            'winner': winner,
            'confidence': self._calculate_confidence(metrics_a, metrics_b)
        }

    def _calculate_confidence(self, metrics_a: Dict, metrics_b: Dict) -> float:
        """计算统计显著性（简化版本）"""
        # 这里使用简化的计算方法
        # 实际应用中应该使用更复杂的统计方法
        sample_size_a = metrics_a.get('sample_size', 0)
        sample_size_b = metrics_b.get('sample_size', 0)

        if sample_size_a < 10 or sample_size_b < 10:
            return 0.5  # 样本太小，置信度低

        total_size = sample_size_a + sample_size_b
        min_size = min(sample_size_a, sample_size_b)

        # 简单的置信度计算
        confidence = min_size / total_size
        return min(confidence * 2, 0.95)  # 最大置信度95%