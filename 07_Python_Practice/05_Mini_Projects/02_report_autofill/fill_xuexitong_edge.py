"""

学习通 / 超星页面：Edge 自动化填写实习报告。



支持两类输入框：

  - textarea

  - contenteditable（含 iframe 内 <body contenteditable="true">）



连接方式（二选一）：

  A) 内置持久化 Edge 配置目录（默认）：适合扫码登录后长期使用。

  B) --cdp 连接你已打开的 Edge（类似「接管当前浏览器」）：

       msedge --remote-debugging-port=9222

       登录并打开报告页后执行：

       python fill_xuexitong_edge.py --cdp http://127.0.0.1:9222



用法：

  复制 xuexitong_config.example.json -> xuexitong_config.json 并按页面修改 field_selector

"""



from __future__ import annotations



import argparse

import json

import sys

from datetime import date

from pathlib import Path



from playwright.sync_api import Frame

from playwright.sync_api import sync_playwright





THIS_DIR = Path(__file__).resolve().parent

PROFILE_DIR = THIS_DIR / ".edge-xuexitong-profile"

CONFIG_PATH = THIS_DIR / "xuexitong_config.json"





def build_unique_report_text(index: int) -> str:

    """刀具开发方向实习报告，按篇号轮换段落，降低全文雷同。"""

    focuses = [

        "数控刀具产品结构熟悉：刀片槽型、刀体接口与夹紧方式对应关系",

        "刀具材料与涂层路线调研：基体、涂层体系与加工材料匹配",

        "切削参数试验准备：线速度、进给、切深与断屑/耐磨指标",

        "刀轨与装夹方案核对：避免干涉与让刀，校验刀具伸出量",

        "工艺文件更新：工序卡、换刀表与检验要点同步",

        "试切问题复盘：振刀、崩刃、尺寸飘移的定位思路",

        "检具与刀具磨损对照：后刀面磨损带测量与换刀阈值",

        "供应商样品比对：同规格刀片一致性抽检记录",

        "安全与现场规范：动平衡、刀柄清洁度与领还登记",

        "技术沟通记录：与工艺/质检就公差带与修模意见",

        "仿真或计算辅助：切削力/温度预估对参数初值修正",

        "阶段性总结：从试制到小批的刀具方案沉淀与改进清单",

    ]

    tasks = [

        "整理试验记录并标注刀位、刀号与材料批次",

        "对照标准件复测关键尺寸与共差项目",

        "汇总异常停线/换刀事件并给出下一步验证计划",

        "将有效参数范围写入团队共享表并标注适用范围",

    ]

    gains = [

        "对刀具—机床—工件系统的匹配关系理解更具体",

        "更重视可重复的试验记录与数据可追溯",

        "在排查加工缺陷时能更快区分「刀具因素」与「工艺因素」",

        "对涂层/几何槽型在断续切削中的表现更有体感",

    ]

    problems = [

        "断续切削时刀片微崩：倾向优化进给与刀尖圆弧匹配",

        "精加工面振纹：排查主轴跳动、刀具悬伸与转速阶跃",

        "尺寸散布：复核对刀基准、热伸长与测量点统一",

    ]



    focus = focuses[(index - 1) % len(focuses)]

    task = tasks[(index + 1) % len(tasks)]

    gain = gains[(index + 3) % len(gains)]

    prob = problems[(index + 2) % len(problems)]

    today = date.today().isoformat()



    return (

        f"【刀具开发实习报告 · 第{index}篇 · {today}】\n\n"

        f"一、本周工作重点\n"

        f"围绕「{focus}」推进；执行层面完成了「{task}」，并形成可追溯记录（编号 TD-{index:02d}）。\n\n"

        f"二、工作过程与实践内容\n"

        f"在导师安排下参与刀具选型与工艺验证：核对刀柄接口与机床刀库匹配；关注刃口状态与磨损发展；"

        f"对关键试切留存样件与测量数据；对不确定项优先查内部标准与历史试验记录后再扩大试验范围。\n\n"

        f"三、收获与体会\n"

        f"{gain}。\n\n"

        f"四、问题与改进措施\n"

        f"典型问题示例：{prob}；改进：小步迭代参数、固定测量方法并规定换刀判定标准，避免一次性大改引入新变量。\n\n"

        f"（说明：本篇与相邻篇在「材料/涂层/试验/问题」侧重点上做了轮换，避免全文复制。）"

    )





def load_config(path: Path) -> dict:

    if not path.exists():

        print(

            f"未找到配置文件：{path}\n"

            f"请先复制 {THIS_DIR / 'xuexitong_config.example.json'} 为 xuexitong_config.json 并填写。",

            file=sys.stderr,

        )

        raise SystemExit(2)

    with open(path, "r", encoding="utf-8") as f:

        raw = json.load(f)

    return {k: v for k, v in raw.items() if not str(k).startswith("_")}





def get_frame_by_iframe_id(page, iframe_id: str) -> Frame:

    """等价于 Selenium：driver.switch_to.frame('<id>')，拿到 iframe 内 document 的 Frame 对象。"""

    sel = f"iframe#{iframe_id}"

    loc = page.locator(sel).first

    loc.wait_for(state="attached", timeout=30_000)

    handle = loc.element_handle()

    if handle is None:

        raise RuntimeError(f"无法获取 iframe 节点: {sel}")

    inner = handle.content_frame()

    if inner is None:

        raise RuntimeError(f"节点不是 iframe 或未产生子文档: {sel}")

    return inner





def ensure_default_content(page) -> None:

    """等价于 Selenium：driver.switch_to.default_content()。

    Playwright 没有全局「当前 frame」句柄；对 Page 的 locator 始终在默认主文档上。

    填写若用的是子 Frame 内的 Locator，填完后直接在此后使用 page 即可视为已回到主页。"""

    _ = page.main_frame





def gather_field_locators(

    page,

    *,

    selector: str,

    include_frames: bool,

    only_visible: bool,

    max_fields: int,

    frames_only: list[Frame] | None = None,

) -> list:

    frames: list[Frame]

    if frames_only is not None:

        frames = frames_only

    elif include_frames:

        frames = list(page.frames)

    else:

        frames = [page.main_frame]



    out: list = []

    seen: set[int] = set()



    for frame in frames:

        loc = frame.locator(selector)

        try:

            n = loc.count()

        except Exception:

            continue

        for i in range(n):

            nth = loc.nth(i)

            try:

                if only_visible and not nth.is_visible():

                    continue

                h = nth.element_handle()

                if h is None:

                    continue

                hid = id(h)

                if hid in seen:

                    continue

                seen.add(hid)

                out.append(nth)

                if len(out) >= max_fields:

                    return out

            except Exception:

                continue



    return out





def fill_field(locator, text: str) -> None:

    """

    textarea 与多数 contenteditable 可用 fill；失败时用 JS 写入纯文本并拆行。

    """

    locator.click(timeout=15_000)

    try:

        locator.fill(text, timeout=120_000)

        return

    except Exception:

        pass



    locator.evaluate(

        """(el, t) => {

          el.focus();

          while (el.firstChild) el.removeChild(el.firstChild);

          const lines = String(t).split(/\\r\\n|\\r|\\n/);

          lines.forEach((line) => {

            const p = document.createElement('p');

            p.textContent = line;

            el.appendChild(p);

          });

        }""",

        text,

    )





def maybe_submit(page, cfg: dict) -> None:

    sub = cfg.get("submit") or {}

    mode = (sub.get("mode") or "none").lower()

    if mode == "none":

        return

    if mode != "global":

        print(

            "submit.mode 当前仅支持 none / global；已跳过自动点击提交。",

            file=sys.stderr,

        )

        return

    sel = sub.get("global_selector") or ""

    if not sel:

        return



    main = page.locator(sel)

    if main.count() > 0:

        main.first.click(timeout=10_000)

        return



    for frame in page.frames:

        loc = frame.locator(sel)

        if loc.count() > 0:

            loc.first.click(timeout=10_000)

            return





def resolve_field_selector(cfg: dict) -> str:

    sel = (cfg.get("field_selector") or cfg.get("textarea_selector") or "").strip()

    if sel:

        return sel

    return 'body[contenteditable="true"]'





def run(

    *,

    config_path: Path,

    url_override: str | None,

    dry_run: bool,

    cdp_url: str | None,

) -> None:

    cfg = load_config(config_path)

    start_url = (url_override or cfg.get("start_url") or "").strip()



    if not start_url and not cdp_url:

        raise SystemExit(

            "start_url 为空：请在 xuexitong_config.json 填写 start_url，或使用 --cdp 连接已打开的 Edge（可不写 start_url）。"

        )



    selector = resolve_field_selector(cfg)

    include_frames = bool(cfg.get("include_frames", True))

    only_visible = bool(cfg.get("only_visible", True))

    max_fields = int(cfg.get("max_textareas") or cfg.get("max_fields") or 30)

    wait_ms = int(cfg.get("wait_after_enter_ms") or 1500)

    iframe_id = (

        (cfg.get("iframe_id") or cfg.get("ueditor_iframe_id") or "")

    ).strip()



    PROFILE_DIR.mkdir(parents=True, exist_ok=True)



    with sync_playwright() as p:

        if cdp_url:

            browser = p.chromium.connect_over_cdp(cdp_url)

            if not browser.contexts:

                raise SystemExit("CDP 已连接但没有上下文：请先打开 Edge 并保持至少一个窗口。")

            context = browser.contexts[0]

            page = context.pages[0] if context.pages else context.new_page()

            if start_url:

                page.goto(start_url, wait_until="domcontentloaded")

        else:

            context = p.chromium.launch_persistent_context(

                str(PROFILE_DIR),

                channel="msedge",

                headless=False,

                viewport={"width": 1360, "height": 900},

                locale="zh-CN",

            )

            page = context.pages[0] if context.pages else context.new_page()

            if start_url:

                page.goto(start_url, wait_until="domcontentloaded")



        input(

            "\n浏览器已就绪。\n"

            "若尚未登录：请先完成扫码登录，并进入「实习提交 → 我的实习 → 报告」，使富文本编辑区出现（contenteditable）。\n"

            "准备好后回到此终端按回车，脚本开始定位并填写…\n\n按回车继续："

        )



        page.wait_for_timeout(wait_ms)



        ue_frame = None

        if iframe_id:

            ue_frame = get_frame_by_iframe_id(page, iframe_id)



        fields = gather_field_locators(

            page,

            selector=selector,

            include_frames=include_frames,

            only_visible=only_visible,

            max_fields=max_fields,

            frames_only=[ue_frame] if ue_frame else None,

        )



        if dry_run:

            scope = f"iframe#{iframe_id} 内" if iframe_id else "扫描到的 frame"

            print(

                f"dry-run：{scope} 匹配到 {len(fields)} 个元素（selector={selector!r}）。"

            )

            if not cdp_url:

                context.close()

            return



        if not fields:

            hint_if = (

                f"已配置 iframe_id={iframe_id!r}，仅在该 iframe 内查找。\n"

                if iframe_id

                else "若正文在 iframe 内，请设置 iframe_id，或保持 include_frames 为 true。\n"

            )

            print(

                f"未匹配到可见元素（selector={selector!r}）。\n"

                f"{hint_if}"

                f"请把 field_selector 改成 F12 → 指向编辑区 → Copy selector。",

                file=sys.stderr,

            )

            if not cdp_url:

                context.close()

            raise SystemExit(3)



        for idx, loc in enumerate(fields, start=1):

            fill_field(loc, build_unique_report_text(idx))



        ensure_default_content(page)



        maybe_submit(page, cfg)

        print(

            f"已填写 {len(fields)} 处字段。提交策略：{(cfg.get('submit') or {}).get('mode', 'none')!r}"

        )



        page.wait_for_timeout(1200)

        if not cdp_url:

            context.close()





def main() -> None:

    parser = argparse.ArgumentParser()

    parser.add_argument(

        "--config",

        type=Path,

        default=CONFIG_PATH,

        help=f"配置文件路径，默认 {CONFIG_PATH}",

    )

    parser.add_argument("--url", default=None, help="覆盖配置里的 start_url")

    parser.add_argument("--dry-run", action="store_true", help="只统计匹配数量，不填写")

    parser.add_argument(

        "--cdp",

        default=None,

        metavar="URL",

        help="已启用远程调试的 Edge，如 http://127.0.0.1:9222（可先手动打开浏览器再接管）",

    )

    args = parser.parse_args()



    run(

        config_path=args.config,

        url_override=args.url,

        dry_run=args.dry_run,

        cdp_url=args.cdp,

    )





if __name__ == "__main__":

    main()


