import os
import time
import random
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# --- 1. 基础配置 ---
opt = Options()
user_data = os.path.abspath("./JD_Profile")
opt.add_argument(f'--user-data-dir={user_data}')
opt.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=opt)

# --- 2. 访问京东 ---
driver.get("https://order.jd.com/center/list.action")

print("=" * 50)
print("【重要】请在 60 秒内完成登录，直到看到订单列表！")
print("=" * 50)

try:
    # 增加等待时间，确保你有足够时间登录
    wait = WebDriverWait(driver, 60)

    # 找“订单号”所在的标签，这是判断页面加载完成的标志
    # 京东订单号通常在 class 包含 'number' 的 a 标签或 span 里
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "span.number, a.number")))

    # 3. 开始抓取
    # 捞出所有的订单行
    order_rows = driver.find_elements(By.CSS_SELECTOR, "tr.tr-th")

    print(f"\n[成功] 本页识别到 {len(order_rows)} 个订单。")
    print("-" * 30)

    for row in order_rows:
        try:
            # 提取订单号和下单时间
            # 京东的结构：dealtime 存时间，number 存单号
            o_time = row.find_element(By.CLASS_NAME, "dealtime").text
            o_id = row.find_element(By.CLASS_NAME, "number").text

            print(f"时间: {o_time} | 订单号: {o_id}")
        except:
            continue

    print("-" * 30)
    print("数据采集完毕！")

except Exception as e:
    print(f"\n[失败] 可能是登录超时或页面未加载完。")
    print(f"具体错误: {e}")

# --- 4. 接入 MySQL 预留区 ---
print("\n" + "=" * 50)
print("如果上面打印出了订单号，说明采集成功！")
confirm = input("现在要开始把数据写入 MySQL 吗？(y/n): ")

if confirm.lower() == 'y':
    print("\n请提供你的 MySQL 配置：")
    print("1. 数据库名 (db_name)")
    print("2. 密码 (password)")
    print("准备好了告诉我，我发你入库代码。")
else:
    print("程序结束。")