#include <windows.h>
#include "../compost.h"
#include "../tcg.h"

WINBASEAPI LPVOID WINAPI KERNEL32$VirtualAlloc (LPVOID lpAddress, SIZE_T dwSize, DWORD flAllocationType, DWORD flProtect);

char *alloc_rw(char *base_address, size_t size) {
	return (char *) KERNEL32$VirtualAlloc(base_address, size, MEM_RESERVE|MEM_COMMIT|MEM_TOP_DOWN, PAGE_READWRITE);
}

char *alloc_rwx(char *base_address, size_t size) {
	return (char *) KERNEL32$VirtualAlloc(base_address, size, MEM_RESERVE|MEM_COMMIT|MEM_TOP_DOWN, PAGE_EXECUTE_READWRITE);
}
