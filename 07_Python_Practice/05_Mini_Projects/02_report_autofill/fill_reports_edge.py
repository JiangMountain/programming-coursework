"""
作业演示：用 Microsoft Edge 打开本地 HTML，批量填写多篇报告正文（内容彼此不同）。

迁移到真实学习通时：
1. 先手动登录（不要把账号密码写进脚本）。
2. F12 检查“报告”输入框、提交按钮的选择器，替换本脚本里的 locator。
3. 遵守学校与平台规则；本演示仅用于本地页面。

运行前：
  pip install -r requirements.txt
  playwright install

运行：
  python fill_reports_edge.py
可选：
  python fill_reports_edge.py --url "https://..."   # 若你已适配选择器，可测真实页面
"""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path

from playwright.sync_api import sync_playwright


THIS_DIR = Path(__file__).resolve().parent
DEMO_HTML = THIS_DIR / "demo_reports.html"


def build_unique_report_text(index: int) -> str:
    """生成第 index 篇报告正文：结构相似但段落组合与侧重点不同，避免全文复制粘贴。"""
    focuses = [
        "熟悉实习单位组织架构与规章制度",
        "阅读岗位相关技术/业务文档并形成笔记",
        "在导师指导下完成基础流程演练",
        "参与小组例会并记录任务拆解与进度",
        "独立完成一项小型任务并进行自测",
        "对外沟通：需求确认与结果反馈",
        "处理异常场景：定位问题与复盘",
        "整理交付物：格式规范与版本记录",
        "协助测试/验收并汇总问题清单",
        "撰写阶段性小结并提出改进建议",
        "跨部门协作中的协调与时间管理",
        "总结实习收获并对后续学习做规划",
    ]
    tasks = [
        "梳理当日工作内容与耗时",
        "列出遇到的三个问题及解决路径",
        "对照岗位要求检查能力缺口",
        "把重复性工作沉淀为清单或模板",
    ]
    gains = [
        "对业务流程的理解由浅入深",
        "沟通表达与文档规范化意识增强",
        "调试与排查问题时更有条理",
        "更安全地处理敏感信息与权限边界",
    ]

    focus = focuses[(index - 1) % len(focuses)]
    task = tasks[(index + 1) % len(tasks)]
    gain = gains[(index + 3) % len(gains)]

    today = date.today().isoformat()
    return (
        f"【实习报告 · 第{index}篇 · 草稿生成于{today}】\n\n"
        f"一、本周工作重点\n"
        f"本周主要围绕「{focus}」展开；在具体执行上，重点完成了「{task}」。\n\n"
        f"二、工作过程\n"
        f"按导师安排拆解任务优先级；遇到不确定项先查证内部文档并与同事确认；"
        f"对关键结论保留截图/链接以便回溯（示例：本周记录编号 R-{index:02d}）。\n\n"
        f"三、收获与体会\n"
        f"{gain}；同时认识到在「细节校验」与「交付节奏」方面仍需加强。\n\n"
        f"四、问题与改进\n"
        f"列举 1–2 个具体问题：如对某流程口径理解不一致；改进措施：补充核对清单并在提交前二次复核。\n\n"
        f"（本篇与第{index - 1 if index > 1 else '—'}篇在段落组合与侧重点上做了区分，避免全文雷同。）"
    )


def fill_demo_page(page) -> None:
    sections = page.locator("section.report")
    count = sections.count()
    if count == 0:
        raise RuntimeError("未找到 section.report：请确认打开的是 demo_reports.html")

    for i in range(count):
        sec = sections.nth(i)
        idx = int(sec.get_attribute("data-report-index") or (i + 1))
        body = sec.locator('textarea[data-role="report-body"]')
        text = build_unique_report_text(idx)
        body.click()
        body.fill(text)

    # 演示：逐篇点击提交（真实站点可能是统一提交或弹窗确认）
    for i in range(count):
        sections.nth(i).locator('button[data-role="submit-one"]').click()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--url",
        default=None,
        help="可选：自定义页面 URL。省略则打开本地 demo_reports.html",
    )
    args = parser.parse_args()

    start_url = args.url
    if start_url is None:
        if not DEMO_HTML.exists():
            raise SystemExit(f"找不到演示页：{DEMO_HTML}")
        start_url = DEMO_HTML.as_uri()

    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=False)
        context = browser.new_context(locale="zh-CN")
        page = context.new_page()
        page.goto(start_url, wait_until="domcontentloaded")

        # 若是本地演示页，结构与脚本一致；真实学习通请改写为你们的定位方式
        if args.url is None:
            fill_demo_page(page)
        else:
            raise SystemExit(
                "你已传入自定义 URL：请在脚本中自行实现对应页面的填写逻辑（locator），"
                "并把 raise 替换为你的步骤。"
            )

        page.wait_for_timeout(1500)
        context.close()
        browser.close()


if __name__ == "__main__":
    main()
