# C / C++ 程序设计

C 语言课程实验与自学练习，共 9 个知识点目录、65 个源文件。01–06 为课程实验按知识点重组，07–09 为自学练习（基础语法笔记、CS50 基础题、单向链表）。

## 知识点目录

- [`01_Basics_and_Operators`](./01_Basics_and_Operators/) — 数据类型、运算符与输入输出（5 个文件）
- [`02_Conditionals`](./02_Conditionals/) — 分支结构（12 个文件）
- [`03_Loops`](./03_Loops/) — 循环结构（10 个文件）
- [`04_Arrays`](./04_Arrays/) — 数组与矩阵（9 个文件）
- [`05_Strings`](./05_Strings/) — 字符串处理（5 个文件）
- [`06_Functions`](./06_Functions/) — 函数与模块化（10 个文件）
- [`07_Self_Study_Basics`](./07_Self_Study_Basics/) — C 基础语法练习（7 个文件）
- [`08_CS50_Exercises`](./08_CS50_Exercises/) — CS50 基础题（4 个文件）
- [`09_Linked_List`](./09_Linked_List/) — 单向链表（3 个文件）

## 运行

用 gcc 编译单个文件：

```bash
gcc 01_Basics_and_Operators/01_increment_operators.c -o demo
./demo
```

涉及 `<math.h>` 的文件需加 `-lm`；扩展名为 `.cpp` 的文件使用 C++ 语法，用 `g++` 编译；链表实验从命令行传入整数参数运行，例如 `./list 3 1 2`。
