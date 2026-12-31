import json
from pathlib import Path

DATA_FILE = Path("data.json")


def load_records():
    if not DATA_FILE.exists():
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []


def save_records(records):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)


def add_record(records):
    date = input("日期(YYYY-MM-DD): ").strip()
    kind = input("类型(收入/支出): ").strip()
    amount = float(input("金额: ").strip())
    category = input("分类(餐饮/交通/工资...): ").strip()
    note = input("备注: ").strip()

    record = {
        "date": date,
        "kind": kind,
        "amount": amount,
        "category": category,
        "note": note,
    }
    records.append(record)
    print("已添加。")


def list_records(records):
    if not records:
        print("暂无记录。")
        return
    for i, r in enumerate(records, start=1):
        print(f"{i}. {r['date']} | {r['kind']} | {r['amount']:.2f} | {r['category']} | {r['note']}")


def main():
    records = load_records()

    while True:
        print("\n==== 记账系统 ====")
        print("1. 添加记录")
        print("2. 查看记录")
        print("3. 保存并退出")
        choice = input("请选择: ").strip()

        if choice == "1":
            add_record(records)
        elif choice == "2":
            list_records(records)
        elif choice == "3":
            save_records(records)
            print("已保存，退出。")
            break
        else:
            print("无效选项，请重试。")


if __name__ == "__main__":
    main()