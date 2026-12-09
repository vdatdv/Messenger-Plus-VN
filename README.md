# Messenger Plus VN — partial source recovery

Derived from the supplied Messenger Plus 589.0.0 IPA via the extracted tweak package. This is not the original full project and cannot build a functional replacement IPA.

- `Sources/`: Objective-C definitions of exported string constants recovered by following Mach-O CFString pointers, not guessed names or reconstructed hook implementations.
- `Resources/`: original bundle assets; localization tables converted from binary plist to editable text.
- `Analysis/`: actual ARM64 disassembly, symbol tables, Objective-C metadata as emitted by llvm-objdump, dependency lists, and hashes for both dylibs.

The AntiUnsend and DisableTyping settings exist in the binary. Their actual implementations have not been recovered into compilable Objective-C/Logos. No fake hook implementations or build workflow are included. This package was not compiled or tested on iOS. The original project is attributed to shajon-dev/Messenger-Plus; respect the upstream license and applicable rights when reusing or distributing these materials.


## Repack the existing injected IPA (589.0.0)

This does not recover or compile the missing source and does not inject a clean IPA. Supply your own authorized, already-injected 589.0.0 template, containing both original dylibs. The template is deliberately not stored in this repository.

```bash
python3 scripts/repack_ipa.py /path/to/template.ipa output/Messenger-Plus-VN-589.0.0.ipa
```

Append `--apply-localizations` to replace the Base and Vietnamese strings with the repository versions. Any modified application must be re-signed before installation. The script verifies the archive and the SHA-256 hashes of both dylibs and the main executable.

For GitHub Actions, switch the repository to **private**, set an Actions repository secret named `IPA_TEMPLATE_URL` to an authorized direct HTTPS download URL for your template, then manually run **Repack existing IPA 589.0.0**. The workflow skips public repositories and does not sign the output. Only run this if you are authorized to store the application in your private CI artifacts.
