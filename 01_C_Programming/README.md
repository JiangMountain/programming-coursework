# C / C++ 程序设计

C 语言课程实验，共 7 个知识点目录、66 个源文件。实验一至实验七的内容按知识点重组，原实验序号不再保留。

## 知识点目录

- [`01_Basics_and_Operators`](./01_Basics_and_Operators/) — 数据类型、运算符与输入输出（5 个文件）
- [`02_Conditionals`](./02_Conditionals/) — 分支结构（12 个文件）
- [`03_Loops`](./03_Loops/) — 循环结构（10 个文件）
- [`04_Arrays`](./04_Arrays/) — 数组与矩阵（9 个文件）
- [`05_Strings`](./05_Strings/) — 字符串处理（5 个文件）
- [`06_Functions`](./06_Functions/) — 函数与模块化（10 个文件）
- [`07_Pointers_Structs`](./07_Pointers_Structs/) — 指针、结构体与复合类型（15 个文件）

## 运行

用 gcc 编译单个文件：

```bash
gcc 01_Basics_and_Operators/01_increment_operators.c -o demo
./demo
```

涉及 `<math.h>` 的文件需加 `-lm`；`07_Pointers_Structs` 下的文件使用 C++ 语法，用 `g++` 编译。
