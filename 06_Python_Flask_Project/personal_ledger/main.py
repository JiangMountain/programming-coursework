# -*- coding: utf-8 -*-
"""程序入口 main.py

创建 Flask 应用，注册 2 个页面路由和 JSON 接口；具体的校验与统计逻辑都在 ledger.py。
运行方式：python main.py，然后用浏览器打开 http://127.0.0.1:5000
"""

import os
import socket
import sys
import threading
import time
import traceback
import webbrowser
from datetime import date
from urllib.parse import quote

# 兼容带 ._pth 的 Python（路径配置模式不会自动把脚本目录加入 sys.path），
# 保证同目录下的 ledger.py、file_handler.py 一定可以被导入。
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from flask import Flask, Response, jsonify, render_template, request

import file_handler
import ledger
from ledger import NotFoundError, ValidationError

app = Flask(__name__)
app.json.ensure_ascii = False  # 接口直接返回中文，方便调试时阅读


# ---------------------------------------------------------------------------
# 页面路由
# ---------------------------------------------------------------------------

@app.route("/")
def index_page():
    """记账明细页：记一笔、筛选查看、修改删除、导出 CSV。"""
    return render_template("index.html", active="index", default_month=ledger.default_month())


@app.route("/stats")
def stats_page():
    """统计与预算页：月度收支统计、类别汇总、预算提醒、图表。"""
    return render_template("stats.html", active="stats", default_month=ledger.default_month())


# ---------------------------------------------------------------------------
# 工具函数
# ---------------------------------------------------------------------------

def _json_body():
    """读取请求体里的 JSON，读不到或格式错误时抛出 ValidationError。"""
    payload = request.get_json(silent=True)
    if payload is None:
        raise ValidationError("请求数据格式不正确，应为 JSON")
    return payload


def _filters_from_query():
    """从 URL 查询参数中提取筛选条件。"""
    args = request.args
    return {
        "start": (args.get("start") or "").strip(),
        "end": (args.get("end") or "").strip(),
        "category": (args.get("category") or "").strip(),
        "type": (args.get("type") or "").strip(),
    }


def _ok(data=None, message=None, status=200):
    body = {"ok": True}
    if data is not None:
        body["data"] = data
    if message:
        body["message"] = message
    return jsonify(body), status


# ---------------------------------------------------------------------------
# JSON 接口
# ---------------------------------------------------------------------------

@app.get("/api/meta")
def api_meta():
    """前端初始化需要的元信息：类别列表、类型列表、默认月份、今天日期。"""
    return _ok({
        "categories": ledger.CATEGORIES,
        "types": ledger.TYPES,
        "default_month": ledger.default_month(),
        "today": date.today().isoformat(),
    })


@app.get("/api/records")
def api_list_records():
    """按条件查询记录列表（F2 查看全部 / F3 日期范围 / F4 类别 / F5 收支类型）。"""
    return _ok(ledger.list_records(_filters_from_query()))


@app.post("/api/records")
def api_add_record():
    """新增一条记录（F1）。"""
    record = ledger.add_record(_json_body())
    return _ok(record, "已记入账本（序号 {}）".format(record["id"]), 201)


@app.put("/api/records/<int:record_id>")
def api_update_record(record_id):
    """按序号修改记录（P1-2）。"""
    record = ledger.update_record(record_id, _json_body())
    return _ok(record, "序号 {} 的记录已修改".format(record_id))


@app.delete("/api/records/<int:record_id>")
def api_delete_record(record_id):
    """按序号删除记录（P1-2）。"""
    record = ledger.delete_record(record_id)
    return _ok(record, "序号 {}（{} {} ¥{:.2f}）已删除".format(
        record["id"], record["date"], record["category"], record["amount"]
    ))


@app.get("/api/export")
def api_export_csv():
    """把当前筛选结果导出为 CSV 文件（P1-3）。"""
    result = ledger.list_records(_filters_from_query())
    csv_text = file_handler.records_to_csv(result["records"])
    filename = "记账明细_{}.csv".format(time.strftime("%Y%m%d_%H%M%S"))
    headers = {
        "Content-Disposition": "attachment; filename=records.csv; filename*=UTF-8''{}".format(quote(filename)),
        "Cache-Control": "no-store",
    }
    return Response(csv_text, mimetype="text/csv; charset=utf-8", headers=headers)


@app.get("/api/stats")
def api_stats():
    """按年月统计（F6）+ 类别汇总（P1-1）+ 预算提醒（P1-4）+ 近 6 个月趋势（P2）。"""
    month = (request.args.get("month") or "").strip() or ledger.default_month()
    data = ledger.monthly_stats(month)
    data["trend"] = ledger.trend(month)
    return _ok(data)


@app.put("/api/budget")
def api_set_budget():
    """设置月度预算（P1-4）。"""
    payload = _json_body()
    if not isinstance(payload, dict):
        raise ValidationError("请求数据格式不正确")
    budget = ledger.set_budget(payload.get("budget"))
    return _ok({"budget": budget}, "月度预算已保存为 ¥{:.2f}".format(budget))


# ---------------------------------------------------------------------------
# 统一错误处理
# ---------------------------------------------------------------------------

def _wants_json():
    return request.path.startswith("/api/")


@app.errorhandler(ValidationError)
def handle_validation_error(err):
    if _wants_json():
        return jsonify({"ok": False, "message": str(err)}), 400
    return str(err), 400


@app.errorhandler(NotFoundError)
def handle_not_found_error(err):
    if _wants_json():
        return jsonify({"ok": False, "message": str(err)}), 404
    return str(err), 404


@app.errorhandler(404)
def handle_404(_err):
    if _wants_json():
        return jsonify({"ok": False, "message": "接口不存在"}), 404
    return '<meta charset="utf-8"><p>页面不存在，<a href="/">返回记账本首页</a></p>', 404


@app.errorhandler(405)
def handle_405(_err):
    if _wants_json():
        return jsonify({"ok": False, "message": "请求方法不被允许"}), 405
    return "请求方法不被允许", 405


@app.errorhandler(Exception)
def handle_unexpected_error(err):
    """兜底异常处理：记录完整堆栈到控制台，前端只看到统一提示，不暴露内部细节。"""
    traceback.print_exc()
    if _wants_json():
        return jsonify({"ok": False, "message": "服务器内部错误，请查看控制台日志后重试"}), 500
    return '<meta charset="utf-8"><p>服务器内部错误，请查看运行窗口的日志。</p>', 500


def _open_browser_when_ready(port):
    """后台线程：等端口可以连接后自动用默认浏览器打开首页，避免页面打开过早报错。"""
    deadline = time.time() + 10
    while time.time() < deadline:
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=0.3):
                break
        except OSError:
            time.sleep(0.15)
    try:
        webbrowser.open("http://127.0.0.1:{}".format(port))
    except Exception:
        pass


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    print("=" * 56)
    print(" 个人记账本已启动：http://127.0.0.1:{}".format(port))
    print(" 数据文件目录：{}".format(os.path.join(BASE_DIR, "data")))
    print(" 浏览器会自动打开首页；若没有反应，请手动访问上面的地址")
    print(" 按 Ctrl+C 或关闭本窗口停止服务")
    print("=" * 56)
    auto_open = "--no-browser" not in sys.argv and os.environ.get("NO_BROWSER") != "1"
    if auto_open:
        threading.Thread(target=_open_browser_when_ready, args=(port,), daemon=True).start()
    try:
        app.run(host="127.0.0.1", port=port, debug=False)
    except OSError as exc:
        print("启动失败：端口 {} 可能已被占用（{}）。".format(port, exc))
        print("请关闭已打开的记账本窗口后重试，或设置环境变量 PORT 换一个端口。")
        sys.exit(1)
