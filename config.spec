x64:
	setg "%COMPOST_TRANSFORMER" "transformer.optimize_only"
	setg "%COMPOST_RESOLVER" "resolver.libtcg_ror13"
	setg "%COMPOST_ALLOCATOR" "allocator.ntalloc"
	setg "%COMPOST_RETRIEVER" "retriever.linked_raw_dll"
	setg "%COMPOST_SLEEPMASK" "sleepmask.libtcg_gpa"
	setg "%COMPOST_LOADER" "loader.libtcg_reflective"
	setg "%COMPOST_INVOKER" "invoker.dll_entrypoint"

	# Used by resolver.patched_pointers (pointers in little-endian format)
	setg "%GMH" "30F8ABE8F97F0000"
	setg "%GPA" "50B6ABE8F97F0000"

	# Used by loader.libtcg_reflective_stomp
	setg "%STOMPABLE_DLL_PATH" "C:\\Windows\\System32\\WsmSvc.dll"
