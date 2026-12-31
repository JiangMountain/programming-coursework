# -*- coding: utf-8 -*-
"""业务逻辑模块 ledger.py

职责：输入校验、记录增删改查、条件筛选、按月统计、类别汇总、
近 6 个月收支趋势、月度预算与超支判断。不直接操作 Flask，也不直接拼页面。
"""

import re
from datetime import date, datetime
from decimal import Decimal, InvalidOperation

import file_handler
from file_handler import DATA_LOCK

CATEGORIES = ["餐饮", "交通", "购物", "学习", "其他"]
TYPES = ["收入", "支出"]

MAX_AMOUNT = Decimal("999999.99")
MAX_NOTE_LEN = 50
DATE_MIN = "2000-01-01"
DATE_MAX = "2100-12-31"

_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_MONTH_RE = re.compile(r"^\d{4}-(0[1-9]|1[0-2])$")


class ValidationError(ValueError):
    """用户提交的数据不合法，接口返回 400 并展示具体原因。"""


class NotFoundError(LookupError):
    """按序号找不到记录，接口返回 404。"""


# ---------------------------------------------------------------------------
# 校验函数
# ---------------------------------------------------------------------------

def validate_date(value, field_name="日期"):
    """校验并返回 YYYY-MM-DD 格式的日期字符串。"""
    if not isinstance(value, str) or not value.strip():
        raise ValidationError("{}不能为空".format(field_name))
    text = value.strip()
    if not _DATE_RE.match(text):
        raise ValidationError("{}格式应为 YYYY-MM-DD，例如 2026-12-29".format(field_name))
    try:
        datetime.strptime(text, "%Y-%m-%d")
    except ValueError:
        raise ValidationError("{}不是真实存在的日期：{}".format(field_name, text))
    if text < DATE_MIN or text > DATE_MAX:
        raise ValidationError("{}需在 2000-01-01 至 2100-12-31 之间".format(field_name))
    return text


def validate_month(value):
    """校验并返回 YYYY-MM 格式的月份字符串。"""
    if not isinstance(value, str) or not _MONTH_RE.match(value.strip()):
        raise ValidationError("月份格式应为 YYYY-MM，例如 2026-12")
    text = value.strip()
    if text < DATE_MIN[:7] or text > DATE_MAX[:7]:
        raise ValidationError("月份需在 2000-01 至 2100-12 之间")
    return text


def validate_amount(value):
    """校验金额：必须是大于 0 且最多两位小数的数字，返回 float。"""
    if value is None or (isinstance(value, str) and not value.strip()):
        raise ValidationError("金额不能为空")
    if isinstance(value, bool) or not isinstance(value, (int, float, str)):
        raise ValidationError("金额必须为数字")
    try:
        amount = Decimal(str(value).strip())
    except (InvalidOperation, ValueError):
        raise ValidationError("金额必须为数字，例如 12.5")
    if not amount.is_finite():
        raise ValidationError("金额必须为数字，例如 12.5")
    if amount <= 0:
        raise ValidationError("金额必须大于 0")
    if amount > MAX_AMOUNT:
        raise ValidationError("单笔金额不能超过 999999.99 元")
    if amount.as_tuple().exponent < -2:
        raise ValidationError("金额最多保留两位小数")
    return float(round(amount, 2))


def validate_record_payload(payload):
    """校验新增/修改记录的提交内容，返回清洗后的字典。"""
    if not isinstance(payload, dict):
        raise ValidationError("提交的数据格式不正确")

    rec_date = validate_date(payload.get("date"))

    category = payload.get("category")
    category = category.strip() if isinstance(category, str) else ""
    if category not in CATEGORIES:
        raise ValidationError("类别必须是：{} 之一".format("、".join(CATEGORIES)))

    rec_type = payload.get("type")
    rec_type = rec_type.strip() if isinstance(rec_type, str) else ""
    if rec_type not in TYPES:
        raise ValidationError("类型只能是“收入”或“支出”")

    amount = validate_amount(payload.get("amount"))

    note = payload.get("note")
    if note is None:
        note = ""
    if not isinstance(note, str):
        raise ValidationError("备注必须为文本")
    note = note.strip()
    if len(note) > MAX_NOTE_LEN:
        raise ValidationError("备注不能超过 {} 个字".format(MAX_NOTE_LEN))

    return {
        "date": rec_date, "category": category, "amount": amount,
        "type": rec_type, "note": note,
    }


def _to_id(value):
    """把路径参数或文件里的序号转成正整数，非法时抛 ValidationError。"""
    if isinstance(value, bool):
        raise ValidationError("序号必须是正整数")
    try:
        number = int(value)
    except (TypeError, ValueError):
        raise ValidationError("序号必须是正整数")
    if number < 1:
        raise ValidationError("序号必须是正整数")
    return number


def _safe_records():
    """读取记录并丢弃结构异常的脏数据，保证后续统计不崩溃。"""
    result = []
    for item in file_handler.load_records():
        if not isinstance(item, dict):
            continue
        try:
            record = {
                "id": int(item.get("id", 0)),
                "date": str(item.get("date", "")),
                "category": str(item.get("category", "")),
                "amount": float(item.get("amount", 0)),
                "type": str(item.get("type", "")),
                "note": str(item.get("note", "")),
            }
        except (TypeError, ValueError):
            continue
        if record["id"] < 1 or not _DATE_RE.match(record["date"]):
            continue
        result.append(record)
    return result


# ---------------------------------------------------------------------------
# 查询与增删改
# ---------------------------------------------------------------------------

def list_records(filters=None):
    """按条件筛选记录，返回 {"records", "count", "income", "expense", "balance"}。

    filters 支持 start（开始日期）、end（结束日期）、category（类别）、type（收支类型），
    空值表示不限制该条件。结果按日期从新到旧、同一天按序号从大到小排序。
    """
    filters = filters or {}
    start = (filters.get("start") or "").strip()
    end = (filters.get("end") or "").strip()
    category = (filters.get("category") or "").strip()
    rec_type = (filters.get("type") or "").strip()

    if start:
        start = validate_date(start, "开始日期")
    if end:
        end = validate_date(end, "结束日期")
    if start and end and start > end:
        raise ValidationError("开始日期不能晚于结束日期")
    if category and category not in CATEGORIES:
        raise ValidationError("筛选类别必须是：{} 之一".format("、".join(CATEGORIES)))
    if rec_type and rec_type not in TYPES:
        raise ValidationError("筛选类型只能是“收入”或“支出”")

    with DATA_LOCK:
        records = _safe_records()

    result = []
    for r in records:
        if start and r["date"] < start:
            continue
        if end and r["date"] > end:
            continue
        if category and r["category"] != category:
            continue
        if rec_type and r["type"] != rec_type:
            continue
        result.append(r)

    result.sort(key=lambda r: (r["date"], r["id"]), reverse=True)

    income = round(sum(r["amount"] for r in result if r["type"] == "收入"), 2)
    expense = round(sum(r["amount"] for r in result if r["type"] == "支出"), 2)
    return {
        "records": result,
        "count": len(result),
        "income": income,
        "expense": expense,
        "balance": round(income - expense, 2),
    }


def add_record(payload):
    """新增一条记录，返回带序号的完整记录。"""
    clean = validate_record_payload(payload)
    with DATA_LOCK:
        records = _safe_records()
        settings = file_handler.load_settings()
        max_id = max([r["id"] for r in records] or [0])
        new_id = max(int(settings.get("next_id", 1)), max_id + 1)
        record = {"id": new_id}
        record.update(clean)
        records.append(record)
        settings["next_id"] = new_id + 1
        file_handler.save_records(records)
        file_handler.save_settings(settings)
        return record


def update_record(record_id, payload):
    """按序号修改一条记录，返回修改后的记录。"""
    rid = _to_id(record_id)
    clean = validate_record_payload(payload)
    with DATA_LOCK:
        records = _safe_records()
        target = next((r for r in records if r["id"] == rid), None)
        if target is None:
            raise NotFoundError("序号为 {} 的记录不存在".format(rid))
        target.update(clean)
        file_handler.save_records(records)
        return target


def delete_record(record_id):
    """按序号删除一条记录，返回被删除的记录。"""
    rid = _to_id(record_id)
    with DATA_LOCK:
        records = _safe_records()
        target = next((r for r in records if r["id"] == rid), None)
        if target is None:
            raise NotFoundError("序号为 {} 的记录不存在".format(rid))
        records.remove(target)
        file_handler.save_records(records)
        return target


# ---------------------------------------------------------------------------
# 统计、预算、趋势
# ---------------------------------------------------------------------------

def default_month():
    """默认展示月份：当前月份有记录就用当前月，否则用最近有记录的月份。"""
    current = date.today().strftime("%Y-%m")
    with DATA_LOCK:
        records = _safe_records()
    months = [r["date"][:7] for r in records if _MONTH_RE.match(r["date"][:7])]
    if not months:
        return current
    latest = max(months)
    return current if current in months else latest


def monthly_stats(month):
    """统计指定月份的总收入、总支出、结余、支出类别汇总与预算使用情况。"""
    month = validate_month(month)
    with DATA_LOCK:
        records = _safe_records()
        settings = file_handler.load_settings()

    month_records = [r for r in records if r["date"][:7] == month]
    income = round(sum(r["amount"] for r in month_records if r["type"] == "收入"), 2)
    expense = round(sum(r["amount"] for r in month_records if r["type"] == "支出"), 2)

    expense_by_category = {}
    for r in month_records:
        if r["type"] == "支出":
            current = expense_by_category.get(r["category"], 0.0)
            expense_by_category[r["category"]] = current + r["amount"]

    breakdown = []
    for cat in CATEGORIES:
        amount = round(expense_by_category.get(cat, 0.0), 2)
        if amount <= 0:
            continue
        breakdown.append({
            "category": cat,
            "amount": amount,
            "percent": round(amount / expense * 100, 1) if expense > 0 else 0.0,
        })
    breakdown.sort(key=lambda item: (-item["amount"], CATEGORIES.index(item["category"])))

    budget = round(float(settings.get("budget", 0.0)), 2)
    if budget <= 0:
        budget_status = "unset"
        remaining = 0.0
        budget_ratio = 0.0
    else:
        budget_ratio = round(expense / budget, 4)
        remaining = round(budget - expense, 2)
        if expense > budget:
            budget_status = "over"
        elif budget_ratio >= 0.8:
            budget_status = "warning"
        else:
            budget_status = "safe"

    return {
        "month": month,
        "income": income,
        "expense": expense,
        "balance": round(income - expense, 2),
        "count": len(month_records),
        "category_breakdown": breakdown,
        "budget": budget,
        "budget_ratio": budget_ratio,
        "remaining": remaining,
        "budget_status": budget_status,
    }


def _shift_month(year_month, delta):
    """把 YYYY-MM 向前/向后平移 delta 个月。"""
    year = int(year_month[:4])
    month = int(year_month[5:7])
    index = year * 12 + (month - 1) + delta
    return "{:04d}-{:02d}".format(index // 12, index % 12 + 1)


def trend(end_month=None, months=6):
    """返回截至 end_month（含）的近 months 个月每月收入、支出，按时间从早到晚排列。"""
    end_month = validate_month(end_month) if end_month else default_month()
    month_list = [_shift_month(end_month, -i) for i in range(months - 1, -1, -1)]
    totals = {m: {"income": 0.0, "expense": 0.0} for m in month_list}

    with DATA_LOCK:
        records = _safe_records()

    for r in records:
        ym = r["date"][:7]
        if ym in totals:
            if r["type"] == "收入":
                totals[ym]["income"] += r["amount"]
            elif r["type"] == "支出":
                totals[ym]["expense"] += r["amount"]

    return [
        {
            "month": ym,
            "label": "{}月".format(int(ym[5:7])),
            "income": round(totals[ym]["income"], 2),
            "expense": round(totals[ym]["expense"], 2),
        }
        for ym in month_list
    ]


def set_budget(value):
    """设置月度预算（> 0 且最多两位小数），返回保存后的预算金额。"""
    if value is None or (isinstance(value, str) and not value.strip()):
        raise ValidationError("预算金额不能为空")
    if isinstance(value, bool) or not isinstance(value, (int, float, str)):
        raise ValidationError("预算必须为数字")
    try:
        budget = Decimal(str(value).strip())
    except (InvalidOperation, ValueError):
        raise ValidationError("预算必须为数字，例如 1800")
    if not budget.is_finite():
        raise ValidationError("预算必须为数字，例如 1800")
    if budget <= 0:
        raise ValidationError("预算必须大于 0")
    if budget > Decimal("99999999.99"):
        raise ValidationError("预算金额不能超过 99999999.99 元")
    if budget.as_tuple().exponent < -2:
        raise ValidationError("预算最多保留两位小数")

    with DATA_LOCK:
        settings = file_handler.load_settings()
        settings["budget"] = round(float(budget), 2)
        file_handler.save_settings(settings)
        return settings["budget"]
