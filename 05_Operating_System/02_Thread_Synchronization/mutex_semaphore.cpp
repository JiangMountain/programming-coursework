#include <windows.h>
#include <stdio.h>  // 替换C++的<iostream>为C语言标准输入输出头文件

#define MAX_COUNT 5  // C语言中更常用#define定义常量（也可保留const int，C99及以上支持）

// 线程函数（Windows API原型在C/C++中通用）
DWORD WINAPI ThreadFunc(LPVOID lpParam) {
    HANDLE hSemaphore = (HANDLE)lpParam;
    int i; 
    for (i=0; i < MAX_COUNT; ++i) {
        // 等待信号量
        WaitForSingleObject(hSemaphore, INFINITE);
        
        // 临界区
        printf("Thread-Id：%d 在临界区: %d\n", GetCurrentThreadId(), i + 1);
        // 模拟工作
        Sleep(1000);

        // 释放信号量
        ReleaseSemaphore(hSemaphore, 1, NULL);
    }
    return 0;
}

int main() {
    // 创建信号量：初始值1，最大值1（二元信号量，等效互斥锁）
    HANDLE hSemaphore = CreateSemaphore(NULL, 1, 1, NULL);

    // 创建三个线程
    HANDLE hThread1 = CreateThread(NULL, 0, ThreadFunc, hSemaphore, 0, NULL);
    HANDLE hThread2 = CreateThread(NULL, 0, ThreadFunc, hSemaphore, 0, NULL);
    HANDLE hThread3 = CreateThread(NULL, 0, ThreadFunc, hSemaphore, 0, NULL);

    // 等待所有线程结束（逐个等待，也可改用WaitForMultipleObjects优化）
    WaitForSingleObject(hThread1, INFINITE);
    WaitForSingleObject(hThread2, INFINITE);
    WaitForSingleObject(hThread3, INFINITE);

    // 关闭线程和信号量句柄，释放资源
    CloseHandle(hThread1);
    CloseHandle(hThread2);
    CloseHandle(hThread3);
    CloseHandle(hSemaphore);

    
    printf("所有线程都结束执行.\n");
    return 0;
}
