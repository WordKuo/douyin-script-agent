"""
知识库工具函数
"""

import json
import re
from typing import List, Dict, Any, Optional
from datetime import datetime

def clean_text(text: str) -> str:
    """清理文本内容"""
    # 移除多余的空白
    text = re.sub(r'\s+', ' ', text).strip()
    # 移除特殊字符（保留中文、英文、数字和基本标点）
    text = re.sub(r'[^\u4e00-\u9fff\w\s\,\.\!\?\:\;\-\(\)\[\]\"]', '', text)
    return text

def extract_hashtags(text: str) -> List[str]:
    """从文本中提取标签"""
    hashtags = re.findall(r'#\w+', text)
    return hashtags

def calculate_read_time(content: List[str]) -> str:
    """计算阅读时间（秒）"""
    total_chars = sum(len(item) for item in content)
    # 假设每秒读5个字符
    read_time = total_chars / 5
    return f"{int(read_time)}秒"

def validate_script_format(script: Dict[str, Any]) -> bool:
    """验证脚本格式"""
    required_fields = ['title', 'hook', 'main_content', 'ending', 'hashtags']

    for field in required_fields:
        if field not in script or not script[field]:
            return False

    # 验证main_content是列表
    if not isinstance(script['main_content'], list):
        return False

    # 验证hashtags是列表
    if not isinstance(script['hashtags'], list):
        return False

    return True

def merge_similar_scripts(script1: Dict, script2: Dict, threshold: float = 0.8) -> Dict:
    """合并相似的脚本"""
    # 计算相似度（简化版本）
    def calculate_similarity(s1, s2):
        # 基于标题和钩子的相似度
        title_sim = len(set(s1['title'].split()) & set(s2['title'].split())) / max(len(s1['title'].split()), len(s2['title'].split()))
        hook_sim = len(set(s1['hook'].split()) & set(s2['hook'].split())) / max(len(s1['hook'].split()), len(s2['hook'].split()))
        return (title_sim + hook_sim) / 2

    similarity = calculate_similarity(script1, script2)

    if similarity >= threshold:
        # 合并脚本，取更好的版本
        if script1.get('performance_score', 0) >= script2.get('performance_score', 0):
            merged = script1.copy()
            merged['related_scripts'] = script2.get('id', [])
        else:
            merged = script2.copy()
            merged['related_scripts'] = script1.get('id', [])
        return merged

    return None

def format_script_for_output(script: Dict[str, Any], format_type: str = 'json') -> str:
    """格式化脚本输出"""
    if format_type == 'json':
        return json.dumps(script, ensure_ascii=False, indent=2)
    elif format_type == 'markdown':
        output = []
        output.append(f"## {script['title']}\n")
        output.append(f"**钩子:** {script['hook']}\n")
        output.append("**内容:**")
        for i, content in enumerate(script['main_content'], 1):
            output.append(f"{i}. {content}")
        output.append(f"\n**结尾:** {script['ending']}")
        output.append(f"\n**标签:** {', '.join(script['hashtags'])}")
        if script.get('bgm_suggestion'):
            output.append(f"\n**BGM建议:** {script['bgm_suggestion']}")
        if script.get('duration_estimate'):
            output.append(f"\n**预估时长:** {script['duration_estimate']}")
        return '\n'.join(output)
    elif format_type == 'text':
        output = []
        output.append(script['title'])
        output.append('=' * len(script['title']))
        output.append(f"\n钩子: {script['hook']}")
        output.append("\n内容:")
        for i, content in enumerate(script['main_content'], 1):
            output.append(f"{i}. {content}")
        output.append(f"\n结尾: {script['ending']}")
        output.append(f"\n标签: {', '.join(script['hashtags'])}")
        if script.get('bgm_suggestion'):
            output.append(f"\nBGM建议: {script['bgm_suggestion']}")
        if script.get('duration_estimate'):
            output.append(f"\n预估时长: {script['duration_estimate']}")
        return '\n'.join(output)
    else:
        raise ValueError(f"Unsupported format type: {format_type}")

def generate_variants(script: Dict[str, Any], count: int = 3) -> List[Dict[str, Any]]:
    """生成脚本变体"""
    variants = []

    for i in range(count):
        variant = script.copy()

        # 修改标题
        if i == 0:
            variant['title'] = f"揭秘！{script['title']}"
        elif i == 1:
            variant['title'] = f"{script['title']}，必看！"
        else:
            variant['title'] = f"原来{script['title']}是这样！"

        # 修改钩子
        hooks = [
            f"你知道为什么{script['title']}吗？",
            f"震惊！{script['title']}的真相",
            f"今天我要分享{script['title']}的秘诀"
        ]
        variant['hook'] = hooks[i % len(hooks)]

        # 修改结尾
        endings = [
            "喜欢的话记得点赞关注，下期更精彩！",
            "赶紧试试吧！有什么问题评论区见！",
            "你觉得怎么样？欢迎在评论区告诉我！"
        ]
        variant['ending'] = endings[i % len(endings)]

        variant['variant_id'] = f"variant_{i+1}"
        variants.append(variant)

    return variants