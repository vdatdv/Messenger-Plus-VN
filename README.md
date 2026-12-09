# Messenger Plus VN — partial source recovery

Derived from the supplied Messenger Plus 589.0.0 IPA via the extracted tweak package. This is not the original full project and cannot build a functional replacement IPA.

- `Sources/`: Objective-C definitions of exported string constants recovered by following Mach-O CFString pointers, not guessed names or reconstructed hook implementations.
- `Resources/`: original bundle assets; localization tables converted from binary plist to editable text.
- `Analysis/`: actual ARM64 disassembly, symbol tables, Objective-C metadata as emitted by llvm-objdump, dependency lists, and hashes for both dylibs.

The AntiUnsend and DisableTyping settings exist in the binary. Their actual implementations have not been recovered into compilable Objective-C/Logos. No fake hook implementations or build workflow are included. This package was not compiled or tested on iOS. The original project is attributed to shajon-dev/Messenger-Plus; respect the upstream license and applicable rights when reusing or distributing these materials.
