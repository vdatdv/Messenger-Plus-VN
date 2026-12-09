#!/usr/bin/env python3
"""Repackage the existing injected Messenger 589.0.0 IPA; not an injector."""
import argparse
import hashlib
import plistlib
import shutil
from pathlib import Path
from zipfile import ZipFile

APP = "Payload/Messenger.app/"
REQUIRED = (
    "Messenger",
    "Frameworks/MessengerPlus.dylib",
    "PlugIns/MessengerNotificationServiceExtension.appex/MSGPNotifyBridge.dylib",
    "MessengerPlus.bundle/vi.lproj/Localizable.strings",
    "MessengerPlus.bundle/Base.lproj/Localizable.strings",
)
ROOT = Path(__file__).resolve().parents[1]

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("--apply-localizations", action="store_true",
                   help="Replace both localization tables from Resources; requires re-signing.")
    a = p.parse_args()
    if a.input.resolve() == a.output.resolve():
        p.error("Input and output must be different.")
    with ZipFile(a.input) as source:
        names = set(source.namelist())
        info = plistlib.loads(source.read(APP + "Info.plist"))
        if info.get("CFBundleIdentifier") != "com.facebook.Messenger" or info.get("CFBundleShortVersionString") != "589.0.0":
            p.error("Expected Messenger 589.0.0 with its original bundle identifier.")
        missing = [APP + x for x in REQUIRED if APP + x not in names]
        if missing:
            p.error("This is not the injected template; missing: " + ", ".join(missing))
        if source.testzip() is not None:
            p.error("Input ZIP failed CRC validation.")
        hashes = {x: hashlib.sha256(source.read(APP + x)).hexdigest()
                  for x in REQUIRED[:3]}
        a.output.parent.mkdir(parents=True, exist_ok=True)
        if a.apply_localizations:
            replacements = {}
            for lang in ("Base", "vi"):
                relative = f"MessengerPlus.bundle/{lang}.lproj/Localizable.strings"
                replacements[APP + relative] = (ROOT / "Resources" / relative).read_bytes()
            with ZipFile(a.output, "w") as dest:
                dest.comment = source.comment
                for entry in source.infolist():
                    dest.writestr(entry, replacements.get(entry.filename, source.read(entry)))
        else:
            shutil.copyfile(a.input, a.output)
    with ZipFile(a.output) as result:
        if result.testzip() is not None:
            raise RuntimeError("Output CRC validation failed.")
        for x, expected in hashes.items():
            assert hashlib.sha256(result.read(APP + x)).hexdigest() == expected, x
    print("Output:", a.output)
    print("Original app executable and both dylibs preserved.")
    print("No compilation or injection performed; sign with your own authorized signing setup before installation.")

if __name__ == "__main__":
    main()
