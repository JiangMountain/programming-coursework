# Programming Coursework

在校编程课程作业与练习的整理仓库。按语言 / 课程分成六个一级目录，每个目录内再按知识点拆分，一个知识点一个文件夹，文件按「序号_英文短名」命名，方便按目录顺序阅读。

## 内容概览

| 目录 | 主题 | 文件数 |
|---|---|---|
| [`01_C_Programming`](./01_C_Programming/) | C 语言：基础语法、分支、循环、数组、字符串、函数、指针与结构体 | 66 |
| [`02_Java_Programming`](./02_Java_Programming/) | Java：输入输出、格式化输出、分支与文件写入 | 1 |
| [`03_Web_Frontend`](./03_Web_Frontend/) | HTML / CSS / JavaScript 实验与静态站点项目 | 37 |
| [`04_Database_MySQL`](./04_Database_MySQL/) | MySQL：建库建表、增删改、查询统计、用户权限 | 5 |
| [`05_Operating_System`](./05_Operating_System/) | 进程创建与线程同步（Windows API） | 4 |
| [`06_Python_Flask_Project`](./06_Python_Flask_Project/) | Flask 个人记账本：完整的前后端项目 | 16 |

## 重点看这两个

- **[`03_Web_Frontend/05_Travel_Site_Project`](./03_Web_Frontend/05_Travel_Site_Project/)** — 「鹭岛漫游」多页面静态站点，原生 HTML + CSS + JS 手写，含响应式导航、滚动动效、表单校验。
- **[`06_Python_Flask_Project/personal_ledger`](./06_Python_Flask_Project/personal_ledger/)** — Flask 记账本，含数据校验、增删改查、月度统计、类别占比图表、预算超支提醒与 CSV 导出，数据以 JSON 原子写入本机。

## 使用

每个一级目录下都有 `README.md`，写明该课程的知识点拆分与运行方式。C 文件用 gcc / g++ 编译，Java 用 javac，网页直接浏览器打开，SQL 在 MySQL 客户端执行，Python 项目按其中的 README 安装依赖后启动。

## 说明

- 仓库只收录源代码与运行所需的静态资源，实验报告等文档未纳入。
- 早期实验代码保留原样（含 GBK 转 UTF-8 的编码统一），未做重构，以体现学习过程。
