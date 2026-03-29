"""
抖音脚本知识库模块
提供市场验证的脚本模式和性能分析功能
"""

from .db import KnowledgeDatabase, ScriptRecord, PatternRecord, TrendRecord
from .patterns import PatternExtractor
from .analytics import PerformanceAnalyzer

__all__ = [
    'KnowledgeDatabase',
    'ScriptRecord',
    'PatternRecord',
    'TrendRecord',
    'PatternExtractor',
    'PerformanceAnalyzer'
]