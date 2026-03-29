import sys

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from agent import DouyinScriptAgent, STYLES

console = Console()


def print_script(script, index: int = 1):
    """用 Rich 美化输出脚本"""
    console.print()
    console.rule(f"[bold cyan]脚本 #{index}[/bold cyan]")

    # 标题
    console.print(Panel(
        script.title,
        title="[bold yellow]标题[/bold yellow]",
        border_style="yellow",
        padding=(0, 2),
    ))

    # 钩子
    console.print(Panel(
        script.hook,
        title="[bold red]前3秒钩子[/bold red]",
        border_style="red",
        padding=(0, 2),
    ))

    # 主体内容
    content_table = Table(show_header=True, header_style="bold magenta", box=None)
    content_table.add_column("分镜", style="cyan", width=6)
    content_table.add_column("文案内容")
    for i, line in enumerate(script.main_content, 1):
        content_table.add_row(f"{i}", line)
    console.print(Panel(content_table, title="[bold blue]主体内容[/bold blue]", border_style="blue"))

    # 结尾
    console.print(Panel(
        script.ending,
        title="[bold green]结尾引导[/bold green]",
        border_style="green",
        padding=(0, 2),
    ))

    # 元信息
    meta_table = Table(show_header=False, box=None)
    meta_table.add_column("项目", style="dim", width=14)
    meta_table.add_column("内容")
    meta_table.add_row("话题标签", " ".join(script.hashtags))
    meta_table.add_row("BGM建议", script.bgm_suggestion)
    meta_table.add_row("预估时长", script.duration_estimate)
    console.print(Panel(meta_table, title="[bold]元信息[/bold]", border_style="dim"))

    console.rule()


def interactive():
    """交互式生成脚本"""
    agent = DouyinScriptAgent()

    console.print("[bold green]抖音美食爆款脚本生成器[/bold green]")
    console.print("输入视频主题，AI 将为你生成专业的短视频脚本\n")

    topic = input("请输入视频主题 (默认: 如何做一碗完美的红烧肉): ").strip()
    if not topic:
        topic = "如何做一碗完美的红烧肉"

    console.print()
    console.print("可选风格:")
    for i, style in enumerate(STYLES, 1):
        console.print(f"  [cyan]{i}.[/cyan] {style}")

    style_input = input("选择风格编号 (默认: 1): ").strip()
    try:
        style_index = int(style_input) - 1
        if 0 <= style_index < len(STYLES):
            style = STYLES[style_index]
        else:
            style = STYLES[0]
    except ValueError:
        style = STYLES[0]

    duration = input("期望视频时长 (默认: 30-60秒): ").strip()
    if not duration:
        duration = "30-60秒"

    count_input = input("生成几个版本 (默认: 1): ").strip()
    try:
        count = int(count_input) if count_input else 1
    except ValueError:
        count = 1

    console.print(f"\n[dim]正在生成 {count} 个脚本，请稍候...[/dim]\n")

    with console.status("[bold green]AI 正在创作中..."):
        if count == 1:
            scripts = [agent.generate(topic, style=style, duration=duration)]
        else:
            scripts = agent.generate_multiple(topic, count=count, duration=duration)

    for i, script in enumerate(scripts, 1):
        print_script(script, i)

    # 保存选项
    save = input("是否保存为文件? (y/n, 默认: y): ").strip()
    if save.lower() != "y":
        return

    import json
    import os
    from datetime import datetime

    output_dir = os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(output_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    # 保存 JSON
    json_path = os.path.join(output_dir, f"script_{topic[:10]}_{timestamp}.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump([s.model_dump() for s in scripts], f, ensure_ascii=False, indent=2)
    console.print(f"[bold green]JSON 已保存到: {json_path}[/bold green]")

    # 保存 Markdown
    md_path = os.path.join(output_dir, f"script_{topic[:10]}_{timestamp}.md")
    with open(md_path, "w", encoding="utf-8") as f:
        for i, s in enumerate(scripts, 1):
            f.write(f"# 脚本 #{i}\n\n")
            f.write(f"## 标题\n{s.title}\n\n")
            f.write(f"## 前3秒钩子\n{s.hook}\n\n")
            f.write("## 主体内容\n\n")
            for j, line in enumerate(s.main_content, 1):
                f.write(f"**分镜 {j}：** {line}\n\n")
            f.write(f"## 结尾引导\n{s.ending}\n\n")
            f.write(f"## 元信息\n\n")
            f.write(f"- **话题标签：** {' '.join(s.hashtags)}\n")
            f.write(f"- **BGM建议：** {s.bgm_suggestion}\n")
            f.write(f"- **预估时长：** {s.duration_estimate}\n\n")
            if i < len(scripts):
                f.write("---\n\n")
    console.print(f"[bold green]Markdown 已保存到: {md_path}[/bold green]")


if __name__ == "__main__":
    try:
        interactive()
    except KeyboardInterrupt:
        console.print("\n[dim]已退出[/dim]")
        sys.exit(0)
    except Exception as e:
        console.print(f"[bold red]错误: {e}[/bold red]")
        sys.exit(1)
