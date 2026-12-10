#include <windows.h>
#include "../tcg.h"

__typeof__(GetModuleHandle) *GET_MODULE_HANDLE __attribute__((section(".text")));
__typeof__(GetProcAddress) *GET_PROC_ADDRESS __attribute__((section(".text")));

FARPROC resolve(char *module, char *func) {
	// Resolver that uses a patched pointer for GetModuleHandle() and GetProcAddress().
	// The base address of KERNEL32 is fixed between reboots, making this feasible.

	HANDLE h = GET_MODULE_HANDLE(module);
	return GET_PROC_ADDRESS(h, func);
}
