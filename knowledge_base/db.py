import json
import sqlite3
from datetime import datetime
from typing import List, Dict, Optional, Any
from dataclasses import dataclass, asdict
import os

@dataclass
class ScriptRecord:
    """脚本记录数据类"""
    id: int = 0
    title: str = ""
    hook: str = ""
    style: str = ""
    main_content: List[str] = None
    ending: str = ""
    hashtags: List[str] = None
    bgm_suggestion: str = ""
    duration_estimate: str = ""
    performance_score: float = 0.0
    views: int = 0
    likes: int = 0
    comments: int = 0
    shares: int = 0
    completion_rate: float = 0.0
    created_at: str = ""
    updated_at: str = ""
    source: str = "generated"  # generated, market_tested, manual
    category: str = "general"

@dataclass
class PatternRecord:
    """模式记录数据类"""
    id: int = 0
    pattern_type: str = ""  # hook, ending, transition, structure
    pattern_content: str = ""
    category: str = ""
    effectiveness_score: float = 0.0
    usage_count: int = 0
    created_at: str = ""
    examples: List[str] = None

@dataclass
class TrendRecord:
    """趋势记录数据类"""
    id: int = 0
    keyword: str = ""
    category: str = ""
    trend_score: float = 0.0
    growth_rate: float = 0.0
    peak_date: str = ""
    created_at: str = ""

class KnowledgeDatabase:
    """知识库数据库管理类"""

    def __init__(self, db_path: str = None):
        if db_path is None:
            db_path = os.path.join(os.path.dirname(__file__), "..", "data", "knowledge_base.db")

        self.db_path = db_path
        self._ensure_data_directory()
        self._init_database()

    def _ensure_data_directory(self):
        """确保数据目录存在"""
        data_dir = os.path.dirname(self.db_path)
        if not os.path.exists(data_dir):
            os.makedirs(data_dir)

    def _init_database(self):
        """初始化数据库表"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()

            # 脚本表
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS scripts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    hook TEXT NOT NULL,
                    style TEXT NOT NULL,
                    main_content TEXT NOT NULL,
                    ending TEXT NOT NULL,
                    hashtags TEXT NOT NULL,
                    bgm_suggestion TEXT,
                    duration_estimate TEXT,
                    performance_score REAL DEFAULT 0.0,
                    views INTEGER DEFAULT 0,
                    likes INTEGER DEFAULT 0,
                    comments INTEGER DEFAULT 0,
                    shares INTEGER DEFAULT 0,
                    completion_rate REAL DEFAULT 0.0,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                    updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
                    source TEXT DEFAULT 'generated',
                    category TEXT DEFAULT 'general'
                )
            ''')

            # 模式表
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS patterns (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    pattern_type TEXT NOT NULL,
                    pattern_content TEXT NOT NULL,
                    category TEXT NOT NULL,
                    effectiveness_score REAL DEFAULT 0.0,
                    usage_count INTEGER DEFAULT 0,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                    examples TEXT DEFAULT '[]'
                )
            ''')

            # 趋势表
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS trends (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    keyword TEXT NOT NULL UNIQUE,
                    category TEXT NOT NULL,
                    trend_score REAL DEFAULT 0.0,
                    growth_rate REAL DEFAULT 0.0,
                    peak_date TEXT,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
            ''')

            # A/B测试表
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS ab_tests (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    test_name TEXT NOT NULL,
                    variant_a TEXT NOT NULL,
                    variant_b TEXT NOT NULL,
                    results TEXT DEFAULT '{}',
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                    completed_at TEXT
                )
            ''')

            conn.commit()

    def save_script(self, script: ScriptRecord) -> int:
        """保存脚本记录"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()

            cursor.execute('''
                INSERT OR REPLACE INTO scripts (
                    title, hook, style, main_content, ending, hashtags,
                    bgm_suggestion, duration_estimate, performance_score,
                    views, likes, comments, shares, completion_rate,
                    source, category, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                script.title, script.hook, script.style,
                json.dumps(script.main_content), script.ending,
                json.dumps(script.hashtags), script.bgm_suggestion,
                script.duration_estimate, script.performance_score,
                script.views, script.likes, script.comments, script.shares,
                script.completion_rate, script.source, script.category,
                script.created_at or datetime.now().isoformat(),
                datetime.now().isoformat()
            ))

            script_id = cursor.lastrowid
            conn.commit()
            return script_id

    def get_scripts_by_category(self, category: str, limit: int = 10) -> List[ScriptRecord]:
        """根据类别获取脚本"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT * FROM scripts
                WHERE category = ? AND source = 'market_tested'
                ORDER BY performance_score DESC, created_at DESC
                LIMIT ?
            ''', (category, limit))

            rows = cursor.fetchall()
            return [self._row_to_script(row) for row in rows]

    def get_top_patterns(self, pattern_type: str, category: str, limit: int = 5) -> List[PatternRecord]:
        """获取最优模式"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT * FROM patterns
                WHERE pattern_type = ? AND category = ?
                ORDER BY effectiveness_score DESC, usage_count DESC
                LIMIT ?
            ''', (pattern_type, category, limit))

            rows = cursor.fetchall()
            return [self._row_to_pattern(row) for row in rows]

    def update_performance_metrics(self, script_id: int, metrics: Dict[str, Any]):
        """更新脚本性能指标"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()

            update_fields = []
            update_values = []

            for field, value in metrics.items():
                if field in ['performance_score', 'views', 'likes', 'comments', 'shares', 'completion_rate']:
                    update_fields.append(f"{field} = ?")
                    update_values.append(value)

            if update_fields:
                update_values.append(script_id)
                cursor.execute(f'''
                    UPDATE scripts SET {', '.join(update_fields)}, updated_at = ?
                    WHERE id = ?
                ''', (*update_values, datetime.now().isoformat()))
                conn.commit()

    def save_pattern(self, pattern: PatternRecord) -> int:
        """保存模式记录"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()

            cursor.execute('''
                INSERT OR REPLACE INTO patterns (
                    pattern_type, pattern_content, category, effectiveness_score,
                    usage_count, created_at, examples
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                pattern.pattern_type, pattern.pattern_content, pattern.category,
                pattern.effectiveness_score, pattern.usage_count,
                pattern.created_at or datetime.now().isoformat(),
                json.dumps(pattern.examples or [])
            ))

            pattern_id = cursor.lastrowid
            conn.commit()
            return pattern_id

    def update_trend(self, keyword: str, category: str, trend_score: float, growth_rate: float):
        """更新趋势数据"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT OR REPLACE INTO trends (keyword, category, trend_score, growth_rate, peak_date)
                VALUES (?, ?, ?, ?, ?)
            ''', (keyword, category, trend_score, growth_rate, datetime.now().isoformat()))
            conn.commit()

    def get_trending_keywords(self, category: str = None, limit: int = 10) -> List[TrendRecord]:
        """获取热门关键词"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()

            if category:
                cursor.execute('''
                    SELECT * FROM trends
                    WHERE category = ?
                    ORDER BY trend_score DESC, growth_rate DESC
                    LIMIT ?
                ''', (category, limit))
            else:
                cursor.execute('''
                    SELECT * FROM trends
                    ORDER BY trend_score DESC, growth_rate DESC
                    LIMIT ?
                ''', (limit,))

            rows = cursor.fetchall()
            return [self._row_to_trend(row) for row in rows]

    def _row_to_script(self, row) -> ScriptRecord:
        """将数据库行转换为ScriptRecord对象"""
        return ScriptRecord(
            id=row[0],
            title=row[1],
            hook=row[2],
            style=row[3],
            main_content=json.loads(row[4]),
            ending=row[5],
            hashtags=json.loads(row[6]),
            bgm_suggestion=row[7],
            duration_estimate=row[8],
            performance_score=row[9],
            views=row[10],
            likes=row[11],
            comments=row[12],
            shares=row[13],
            completion_rate=row[14],
            created_at=row[15],
            updated_at=row[16],
            source=row[17],
            category=row[18]
        )

    def _row_to_pattern(self, row) -> PatternRecord:
        """将数据库行转换为PatternRecord对象"""
        return PatternRecord(
            id=row[0],
            pattern_type=row[1],
            pattern_content=row[2],
            category=row[3],
            effectiveness_score=row[4],
            usage_count=row[5],
            created_at=row[6],
            examples=json.loads(row[7]) if row[7] else []
        )

    def _row_to_trend(self, row) -> TrendRecord:
        """将数据库行转换为TrendRecord对象"""
        return TrendRecord(
            id=row[0],
            keyword=row[1],
            category=row[2],
            trend_score=row[3],
            growth_rate=row[4],
            peak_date=row[5],
            created_at=row[6]
        )