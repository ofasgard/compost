# compost

*Mix together all your scraps of unwanted tradecraft, and let's grow something new!*

This is an experiment in collecting composable post-exploitation tradecraft into a single modular implant. The idea is to split out the major functions of a DLL reflective loader, such as decrypting the payload or sleep masking, into separate components. These are mixed in at link-time.

The composable "scraps" of tradecraft are defined in `scraps.spec`. You configure which ones will be used (and what arguments are passed to them) by using the variables defined in `compost.spec`.  To see a list of these configurable labels and their default values, do:

```sh
$ cpl info compost.spec
```

Currently, we implement the following composable "scraps" of tradecraft:

- **Transformer**: Defines which Crystal Palace binary transformations are applied to the implant. For example, `optimize_only` corresponds to "make pic +gofirst +optimize".
- **Resolver**: Defines how the implant dynamically resolves Windows APIs. For example, `libtcg_ror13` uses the ROR13 resolution functions bundled with LibTCG.
- **Allocator**: Defines how the implant allocates RW and RWX memory. For example, `virtualalloc` simply uses the `VirtualAlloc()` function via the configured resolver.
- **Retriever**: Defines how the implant retrieves and unpacks the DLL capability. For example, `linked_xor_dll` uses a XOR-obfuscated DLL embedded into the implant with a randomly-generated key.
- **Sleepmask**: Defines how the implant hooks sleep APIs while reflectively loading the capability, and provides an implementation for obfuscating or deobfuscating it in memory. For example, `libtcg_gpa` uses an embedded PICO to perform sleepmasking and relies on LibTCG to load it into memory.
- **Loader**: Defines how the implant reflectively loads the DLL capability. For example, `libtcg_reflective` uses the reflective DLL loader implementation bundled with LibTCG.
- **Invoker**: Defines how the implant transfers execution to the loaded DLL capability. For example, `dll_entrypoint` just invokes the entrypoint of the DLL directly.

> **Here Be Dragons!** This project is still in an early stage of development. It's very much an early WIP, and seeing whether this "composable implant" idea works and is reliable is part of what I'm trying to experiment with. I welcome issues, pull requests, and ideas about what kind of configurable/composable functionality this project should include. 

## Composing an Implant

To build the COFF artifacts and compose an implant using the default settings:

```sh
$ scripts/build.sh
$ cpl link compost.spec path/to/test.x64.dll compost.bin
```

If you want to choose which scraps your implant will use, you can either modify `compost.spec` directly or you can pass in non-default values from the commandline:

```sh
$ cpl link compost.spec path/to/test.x64.dll compost.bin "%COMPOST_TRANSFORMER=transformer.optimize_mutate"
```

In the example above, the `transformer.optimize_mutate` transformer will be used to build and link the implant. The resulting `compost.bin` file contains your shellcode.

To find the full list of labels that are available for you to use, check `scraps.spec`. When this repo is more stable, I'll add some documentation that lists them all in one place.

## Expanding and Contributing Tradecraft

If you wanted to add (for example) a new reflective loader to the project, here's how you'd do it:

1. Write your loader source code in `src/loaders/`, using the existing modules as a template. 
2. Modify the `Makefile` to ensure your source code gets compiled into object files by the build script. 
3. Add a new label to `scraps.spec` such as `loader.my_cool_loader.x64` which defines how Crystal Palace should load and merge/link your loader.

The most important thing is that your code follows the APIs defined in `compost.h`; this is how we ensure compatibility between the modular components. If you're writing a reflective loader, for example, you should have a `load_dll()` function that takes a pointer to a raw DLL and populates the `LOADED_DLL` struct provided. If you want your loader to support sleepmasking via hooking `GetProcAddress()`, it should use `get_sleep_hook()` to retrieve the `GetProcAddress` pointer that your loader will pass to the capability.

## Disclaimer

*This project is released strictly for educational purposes, and is intended solely for use by authorised parties performing legitimate security research and red team assessments. My only intention is to share my work for the purposes of uplifting security.*
