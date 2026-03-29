import json
import os
import re

from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from models import VideoScript
from prompts import SCRIPT_GENERATOR_PROMPT


def repair_json(text: str) -> str:
    """修复常见的 LLM JSON 输出问题"""
    # 去掉 BOM 和首尾空白
    text = text.strip().lstrip("\ufeff")
    # 单引号 → 双引号
    text = text.replace("'", '"')
    # 去掉尾部逗号: ,] → ]   ,} → }
    text = re.sub(r',\s*([}\]])', r'\1', text)
    # 去掉 // 行注释
    text = re.sub(r'//[^\n]*', '', text)
    # 修复 JSON 数组中缺少开头引号的值: , #xxx" → , "#xxx"
    text = re.sub(r',\s+(?!")([^,\]]*?")', r', "\1', text)
    # 修复字符串值内部未转义的双引号（逐字符扫描）
    text = _fix_unescaped_quotes(text)
    return text


def _fix_unescaped_quotes(text: str) -> str:
    """修复 JSON 字符串值内部的未转义双引号"""
    result = []
    i = 0
    in_string = False

    while i < len(text):
        ch = text[i]

        if ch == '\\' and in_string and i + 1 < len(text):
            result.append(ch)
            result.append(text[i + 1])
            i += 2
            continue

        if ch == '"':
            if not in_string:
                in_string = True
                result.append(ch)
            else:
                # 判断这个引号是字符串结束还是内部未转义引号
                # 往后看，如果下一个非空白字符是 , } ] : 则是合法结束
                j = i + 1
                while j < len(text) and text[j] in ' \t':
                    j += 1
                if j >= len(text) or text[j] in ',}]:\n\r':
                    # 合法的字符串结束
                    in_string = False
                    result.append(ch)
                else:
                    # 字符串内部的未转义引号，转义之
                    result.append('\\"')
        else:
            result.append(ch)

        i += 1

    return ''.join(result)

def _fix_array_kv_pairs(text: str) -> str:
    """修复数组内混入 key:value 对的问题，如 ["key": "val", ...] → ["val", ...]"""
    # 匹配 "xxx": 后跟换行和 "yyy" 的模式，替换为仅保留 "yyy"
    text = re.sub(r'"[^"]*"\s*:\s*\n?\s*"', '"', text)
    return text


load_dotenv()

STYLES = [
    "探店打卡",
    "菜谱教程",
    "猎奇试吃",
    "美食测评",
    "吃播分享",
    "厨房技巧",
    "食材科普",
    "创意摆盘",
]


class DouyinScriptAgent:
    def __init__(self):
        api_key = os.getenv("ANTHROPIC_API_KEY")
        base_url = os.getenv("ANTHROPIC_BASE_URL")
        model_name = os.getenv("MODEL_NAME", "glm-4.5-air")

        if not api_key:
            raise ValueError("请在 .env 文件中设置 ANTHROPIC_API_KEY")

        kwargs = {"api_key": api_key, "model": model_name}
        if base_url:
            kwargs["base_url"] = base_url

        self.llm = ChatAnthropic(**kwargs, temperature=0.8)
        self.prompt = ChatPromptTemplate.from_template(SCRIPT_GENERATOR_PROMPT)
        self.chain = self.prompt | self.llm | StrOutputParser()

    def generate(
        self,
        topic: str,
        style: str = "菜谱教程",
        duration: str = "30-60秒",
    ) -> VideoScript:
        """根据主题生成抖音美食视频脚本"""
        result = self.chain.invoke({
            "topic": topic,
            "style": style,
            "duration": duration,
        })

        # 用正则提取 JSON 块（兼容 markdown 代码块包裹和裸 JSON）
        cleaned = self._extract_json(result)
        data = json.loads(cleaned)
        return self._normalize(data)

    @staticmethod
    def _normalize(data: dict) -> VideoScript:
        """修复模型输出中 main_content 结构错误（key:value 对 → 纯字符串数组）"""
        mc = data.get("main_content", [])
        if isinstance(mc, dict):
            # 模型把数组输出了 {"key": "value"} 对象，取所有 value 组成列表
            data["main_content"] = list(mc.values())
        elif isinstance(mc, list):
            fixed = []
            for item in mc:
                if isinstance(item, str):
                    fixed.append(item)
                elif isinstance(item, dict):
                    # 数组元素是 {"key": "value"}，取 value
                    fixed.extend(item.values())
            data["main_content"] = fixed
        return VideoScript(**data)

    @staticmethod
    def _extract_json(text: str) -> str:
        """从 LLM 输出中提取并修复 JSON"""
        # 优先匹配 markdown 代码块中的 JSON
        m = re.search(r'```(?:json)?\s*(\{[\s\S]*?\})\s*```', text)
        if m:
            raw = m.group(1)
        else:
            # 用花括号平衡匹配，避免贪婪匹配超出范围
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

        # 尝试直接解析
        try:
            json.loads(raw)
            return raw
        except json.JSONDecodeError:
            pass

        # 尝试修复后解析
        repaired = repair_json(raw)
        try:
            json.loads(repaired)
            return repaired
        except json.JSONDecodeError:
            pass

        # 最后尝试：将数组内的 "key": "value" 对替换为纯 value
        repaired2 = _fix_array_kv_pairs(repaired)
        try:
            json.loads(repaired2)
            return repaired2
        except json.JSONDecodeError as e:
            raise ValueError(f"JSON 解析失败: {e}\n原始输出:\n{text}") from e

    def generate_multiple(self, topic: str, count: int = 3, **kwargs) -> list[VideoScript]:
        """为同一主题生成多个不同风格的脚本"""
        scripts = []
        selected_styles = STYLES[:count] if count <= len(STYLES) else STYLES
        for style in selected_styles:
            script = self.generate(topic, style=style, **kwargs)
            scripts.append(script)
        return scripts
