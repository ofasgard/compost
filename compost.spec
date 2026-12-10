x64:
	meta "name" "compost"
	meta "describe" "A composable reflective loader. For CPL v20261210."
	meta "license" "GNU GPL v2"
	meta "author" "Callum Murphy-Hale @greebledeviser"

	defval "%COMPOST_TRANSFORMER" "Defines which CPL transformations should be applied." "transformer.optimize_only"
	defval "%COMPOST_RESOLVER" "Defines how the implant dynamically resolves Windows APIs." "resolver.libtcg_ror13"
	defval "%COMPOST_ALLOCATOR" "Defines how the implant allocates RW and RWX memory." "allocator.ntalloc"
	defval "%COMPOST_RETRIEVER" "Defines how the implant retrieves and unpacks the DLL capability." "retriever.linked_raw_dll"
	defval "%COMPOST_SLEEPMASK" "Defines how the implant hooks sleep APIs while reflectively loading the capability" "sleepmask.libtcg_gpa"
	defval "%COMPOST_LOADER" "Defines how the implant reflectively loads the DLL capability." "loader.libtcg_reflective"
	defval "%COMPOST_INVOKER" "Defines how the implant transfers execution to the loaded DLL capability." "invoker.dll_entrypoint"

	defval "%GMH" "Little-endian pointer to GetModuleHandle() [resolver.patched_pointers]" "30F8ABE8F97F0000"
	defval "%GPA" "Little-endian pointer to GetProcAddress() [resolver.patched_pointers]" "50B6ABE8F97F0000"
	defval "%STOMPABLE_DLL_PATH" "Location of the module to use for DLL stomping [loader.libtcg_reflective_stomp]" "C:\\Windows\\System32\\WsmSvc.dll"

	echo "Let's make some compost!"

	# Load our central module.
	load "bin/compost.x64.o"

	# Load in our chosen binary transformer spec.
	call "scraps.spec" %COMPOST_TRANSFORMER

	# Merge in LibTCG.
	mergelib "lib/libtcg/libtcg.x64.zip"

	# Load in our chosen resolver spec.
	call "scraps.spec" %COMPOST_RESOLVER

	# Load in our chosen allocator spec.
	call "scraps.spec" %COMPOST_ALLOCATOR

	# Load in our chosen retriever spec.
	call "scraps.spec" %COMPOST_RETRIEVER

	# Load in our chosen sleepmask spec.
	call "scraps.spec" %COMPOST_SLEEPMASK

	# Load in our chosen loader spec.
	call "scraps.spec" %COMPOST_LOADER

	# Load in our chosen invoker spec.
	call "scraps.spec" %COMPOST_INVOKER

	# Export as PIC.
	export
