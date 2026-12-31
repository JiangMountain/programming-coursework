import time
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options

# 1. 强制配置环境
opt = Options()
opt.add_argument('--remote-allow-origins=*')  # 解决通讯问题
opt.add_argument('--disable-gpu')  # 禁用GPU加速，防止黑屏
opt.add_argument('--no-sandbox')  # 禁用沙盒模式
opt.add_argument('--disable-dev-shm-usage')  # 解决资源限制

# 2. 显式指向你放在项目下的驱动
# 请确保 D:\CS\python\item\爬虫\pythonProject\msedgedriver.exe 这个文件真实存在
driver_path = r'D:\CS\python\item\爬虫\pythonProject\msedgedriver.exe'
service = Service(executable_path=driver_path)

try:
    print("正在启动浏览器... Starting browser...")
    driver = webdriver.Edge(service=service, options=opt)

    driver.get("https://www.baidu.com")
    print("成功！当前页面标题是:", driver.title)

    time.sleep(5)
except Exception as e:
    print(f"\n！！！运行出错 Error！！！\n{e}")
finally:
    if 'driver' in locals():
        driver.quit()