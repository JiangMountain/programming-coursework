#include <windows.h>
#include <stdio.h>

HANDLE hSem;

DWORD WINAPI FirstThread(LPVOID lpParam) {
    printf("线程1正在执行\n");
    Sleep(800);
    printf("线程1执行完毕，通知线程2\n");
    ReleaseSemaphore(hSem, 1, NULL);
    return 0;
}

DWORD WINAPI SecondThread(LPVOID lpParam) {
    WaitForSingleObject(hSem, INFINITE);
    printf("线程2收到信号，开始执行\n");
    Sleep(800);
    printf("线程2执行完毕\n");
    return 0;
}

int main() {
    hSem = CreateSemaphore(NULL, 0, 1, NULL);

    HANDLE hT1 = CreateThread(NULL, 0, FirstThread, NULL, 0, NULL);
    HANDLE hT2 = CreateThread(NULL, 0, SecondThread, NULL, 0, NULL);

    WaitForSingleObject(hT1, INFINITE);
    WaitForSingleObject(hT2, INFINITE);

    CloseHandle(hT1);
    CloseHandle(hT2);
    CloseHandle(hSem);

    printf("线程同步实验结束\n");
    return 0;
}

