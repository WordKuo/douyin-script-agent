from pydantic import BaseModel, Field


class VideoScript(BaseModel):
    """抖音爆款美食视频脚本"""
    title: str = Field(description="视频标题，要吸引眼球、有悬念")
    hook: str = Field(description="前3秒钩子文案，抓住用户注意力")
    main_content: list[str] = Field(description="视频主体内容，每条为一个分镜/一段文案")
    ending: str = Field(description="结尾引导，如点赞、关注、评论等互动话术")
    hashtags: list[str] = Field(description="推荐的话题标签")
    bgm_suggestion: str = Field(description="BGM风格建议")
    duration_estimate: str = Field(description="预估视频时长，如 30s / 60s")
