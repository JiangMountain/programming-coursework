#include <iostream>
#include <windows.h>
using namespace std;

int main()
{
    STARTUPINFO si;
    PROCESS_INFORMATION pi;

    ZeroMemory(&si, sizeof(si));
    si.cb = sizeof(si);
    ZeroMemory(&pi, sizeof(pi));

    BOOL ret = CreateProcess(
        NULL,
        (LPSTR)"child.exe",   
        NULL,
        NULL,
        FALSE,
        0,
        NULL,
        NULL,
        &si,
        &pi
    );

    if (!ret)
    {
        cout << "创建子进程失败！错误码：" << GetLastError() << endl;
        return 1;
    }

    cout << "父进程：成功创建子进程，等待子进程退出..." << endl;

    WaitForSingleObject(pi.hProcess, INFINITE);

    CloseHandle(pi.hProcess);
    CloseHandle(pi.hThread);

    cout << "父进程收到：子进程已经退出。父进程结束。" << endl;
    return 0;
}

