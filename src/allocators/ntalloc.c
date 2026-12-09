#include <windows.h>
#include "../compost.h"
#include "../tcg.h"

WINBASEAPI HANDLE WINAPI KERNEL32$GetCurrentProcess();
WINBASEAPI NTSTATUS NTAPI NTDLL$NtAllocateVirtualMemory(HANDLE ProcessHandle, PVOID *BaseAddress, ULONG_PTR ZeroBits, PSIZE_T RegionSize, ULONG AllocationType, ULONG Protect);

char *alloc_rw(char *base_address, size_t size) {
	HANDLE proc = KERNEL32$GetCurrentProcess();
	PVOID ptr = NULL;

	NTDLL$NtAllocateVirtualMemory(proc, &ptr, 0, &size, MEM_RESERVE|MEM_COMMIT|MEM_TOP_DOWN, PAGE_READWRITE);

	return ptr;
}

char *alloc_rwx(char *base_address, size_t size) {
	HANDLE proc = KERNEL32$GetCurrentProcess();
	PVOID ptr = NULL;

	NTDLL$NtAllocateVirtualMemory(proc, &ptr, 0, &size, MEM_RESERVE|MEM_COMMIT|MEM_TOP_DOWN, PAGE_EXECUTE_READWRITE);

	return ptr;
}
