# -*- coding: utf-8 -*-
"""文件读写模块 file_handler.py

职责：只负责把数据安全地写入磁盘、从磁盘读回，以及把记录转换成 CSV 文本。
校验、筛选、统计等业务规则全部放在 ledger.py 中，本模块不处理。
"""

import csv
import io
import json
import os
import tempfile
import threading
import time

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
RECORDS_FILE = os.path.join(DATA_DIR, "records.json")
SETTINGS_FILE = os.path.join(DATA_DIR, "settings.json")

# 业务层与文件层共用同一把可重入锁，避免多个请求同时“读-改-写”造成数据丢失
DATA_LOCK = threading.RLock()

DEFAULT_SETTINGS = {"budget": 1800.0, "next_id": 1}


def _ensure_data_dir():
    """确保 data 目录存在。"""
    os.makedirs(DATA_DIR, exist_ok=True)


def _write_json_atomic(path, data):
    """先写临时文件再原子替换，避免写到一半程序崩溃把原文件写坏。"""
    _ensure_data_dir()
    fd, tmp_path = tempfile.mkstemp(prefix=".tmp_", suffix=".json", dir=DATA_DIR)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        os.replace(tmp_path, path)
    except Exception:
        if os.path.exists(tmp_path):
            try:
                os.remove(tmp_path)
            except OSError:
                pass
        raise


def _backup_corrupted(path):
    """数据文件损坏时改名备份，保留现场，返回备份文件路径（失败返回 None）。"""
    backup = "{}.broken-{}".format(path, time.strftime("%Y%m%d%H%M%S"))
    try:
        os.replace(path, backup)
    except OSError:
        return None
    return backup


def load_records():
    """读取全部记录。

    - 文件不存在：返回空列表（首次运行场景）；
    - JSON 内容损坏或顶层结构不对：备份损坏文件后返回空列表，程序仍可启动。
    """
    with DATA_LOCK:
        if not os.path.exists(RECORDS_FILE):
            return []
        try:
            with open(RECORDS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            if not isinstance(data, list):
                raise ValueError("records.json 顶层应为列表")
            return data
        except (OSError, ValueError) as exc:
            print("[警告] 读取 {} 失败（{}），已备份损坏文件并返回空账本。".format(RECORDS_FILE, exc))
            _backup_corrupted(RECORDS_FILE)
            return []


def save_records(records):
    """保存全部记录（原子写入）。"""
    with DATA_LOCK:
        _write_json_atomic(RECORDS_FILE, records)


def load_settings():
    """读取设置（月度预算、下一个记录序号）。字段缺失或类型不对时用默认值补齐。"""
    settings = dict(DEFAULT_SETTINGS)
    with DATA_LOCK:
        if os.path.exists(SETTINGS_FILE):
            try:
                with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
                if isinstance(data, dict):
                    settings.update(data)
            except (OSError, ValueError) as exc:
                print("[警告] 读取 {} 失败（{}），已备份损坏文件并使用默认设置。".format(SETTINGS_FILE, exc))
                _backup_corrupted(SETTINGS_FILE)
    try:
        settings["budget"] = float(settings.get("budget", DEFAULT_SETTINGS["budget"]))
    except (TypeError, ValueError):
        settings["budget"] = DEFAULT_SETTINGS["budget"]
    try:
        settings["next_id"] = int(settings.get("next_id", DEFAULT_SETTINGS["next_id"]))
    except (TypeError, ValueError):
        settings["next_id"] = DEFAULT_SETTINGS["next_id"]
    if settings["budget"] < 0:
        settings["budget"] = DEFAULT_SETTINGS["budget"]
    if settings["next_id"] < 1:
        settings["next_id"] = 1
    return settings


def save_settings(settings):
    """保存设置（原子写入）。"""
    with DATA_LOCK:
        _write_json_atomic(SETTINGS_FILE, settings)


def records_to_csv(records):
    """把记录列表转成 CSV 文本。

    开头加 BOM（\\ufeff），Windows 下双击用 Excel 打开中文不乱码。
    """
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["序号", "日期", "类别", "类型", "金额", "备注"])
    for r in records:
        writer.writerow([
            r.get("id", ""),
            r.get("date", ""),
            r.get("category", ""),
            r.get("type", ""),
            "{:.2f}".format(float(r.get("amount", 0))),
            r.get("note", ""),
        ])
    return "\ufeff" + buffer.getvalue()
