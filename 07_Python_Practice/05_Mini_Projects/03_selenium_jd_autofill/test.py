import random
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By


def auto_fill_pro():
    options = Options()

    # 【核心修改】使用本地浏览器配置文件，免去重复登录
    # Windows 路径通常如下，请确保替换为你的用户名
    # User Data 路径可以通过在 Chrome 地址栏输入 chrome://version/ 查看
    user_path = r"--user-data-dir=C:\Users\你的用户名\AppData\Local\Google\Chrome\User Data"
    options.add_argument(user_path)

    driver = webdriver.Chrome(options=options)

    try:
        # 直接跳转到实习页面（请替换为你报告列表的真实URL）
        # Direct navigation to the report list URL
        driver.get("https://apps.chaoxing.com/...")

        print("正在检测页面元素...")
        time.sleep(3)  # 等待页面加载

        # 尝试多种定位方式，防止找不着按钮
        # Try multiple ways to find the "Fill" button
        buttons = driver.find_elements(By.XPATH, "//a[contains(text(),'填写') or contains(text(),'编辑')]")

        if not buttons:
            print("未找到‘填写’按钮，请确认是否已进入报告列表页。")
            input("请手动点击进入报告页，然后在此处按回车继续...")
            buttons = driver.find_elements(By.XPATH, "//a[contains(text(),'填写')]")

        print(f"检测到 {len(buttons)} 篇待处理报告")

        for i in range(len(buttons)):
            # 重新获取按钮以防页面刷新
            current_btns = driver.find_elements(By.XPATH, "//a[contains(text(),'填写')]")
            if i >= len(current_btns): break

            current_btns[i].click()
            time.sleep(3)

            # 生成不重复的刀具研发内容
            actions = ["研究了", "测试了", "分析了", "复核了"]
            items = ["硬质合金刀片涂层", "3D仿真切削参数", "磨床砂轮进给量", "刀具前角磨损"]
            content = f"今日{random.choice(actions)}{random.choice(items)}，数据符合研发预期。"

            # 自动填写
            try:
                # 针对学习通可能的 iframe 嵌套处理
                if len(driver.find_elements(By.TAG_NAME, "iframe")) > 0:
                    driver.switch_to.frame(0)  # 切换到第一个框架

                text_area = driver.find_element(By.CLASS_NAME, "edui-editor-body")
                text_area.clear()  # 清空原有内容
                text_area.send_keys(content)
                print(f"成功填写第 {i + 1} 篇")

                driver.switch_to.default_content()  # 切回主文档
            except Exception as e:
                print(f"第 {i + 1} 篇填写失败: {e}")

            driver.back()
            time.sleep(random.uniform(2, 4))

    finally:
        print("所有任务执行完毕。")
        input("按回车关闭浏览器...")  # 防止窗口闪退


if __name__ == "__main__":
    auto_fill_pro()