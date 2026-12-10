import os, re, shutil, subprocess, sys

MANIFEST = "APH-OnManager.addon"
CORE = "CORE/APH-OnManager.lua"


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout


def released_code_tag():
    for tag in git("tag", "--list", "Version-*", "--sort=-creatordate").split():
        if not git("log", "-1", "--format=%s", tag + "^{commit}").startswith("chore: data update"):
            return tag
    sys.exit("No code release tag found, so there is no released code to ship the data with.")


manifest = open(MANIFEST, encoding="utf-8").read()
version = re.search(r"^## Version: *(\S+)", manifest, re.M).group(1)
addon_version = re.search(r"^## AddOnVersion: *(\S+)", manifest, re.M).group(1)
header = next(l for l in open("CHANGELOG.md", encoding="utf-8").read().split("\n") if l.startswith("### Version "))
if version not in header:
    sys.exit(f"The top changelog entry ({header}) is not version {version}.")

base = released_code_tag()
print(f"Shipping the code from {base} with the data from main, as version {version}.")
git("checkout", base, "--", ".")
shutil.rmtree("DATA")
git("checkout", "HEAD", "--", "DATA", ".github")

text = open(MANIFEST, encoding="utf-8").read()
text = re.sub(r"^(## Version: *)\S+", lambda m: m.group(1) + version, text, flags=re.M)
text = re.sub(r"^(## AddOnVersion: *)\S+", lambda m: m.group(1) + addon_version, text, flags=re.M)
open(MANIFEST, "w", encoding="utf-8").write(text)

text = open(CORE, encoding="utf-8").read()
text, count = re.subn(r'(AoM\.VERSION = ")[^"]*(")', lambda m: m.group(1) + version + m.group(2), text)
if count != 1:
    sys.exit(f"AoM.VERSION was found {count} times in {CORE}.")
open(CORE, "w", encoding="utf-8").write(text)

released = open("CHANGELOG.md", encoding="utf-8").read()
entry = f"{header}\n*   **Database:**\n    *   Database Update\n\n"
open("CHANGELOG.md", "w", encoding="utf-8").write(entry + released)

subprocess.run([sys.executable, ".github/actions/markdown-check/generate_changelog.py",
                "--changelog-md", "CHANGELOG.md", "--version", version,
                "--out-bbcode", "CHANGELOG_BBCODE.txt", "--out-github", "CHANGELOG_GFM.txt",
                "--out-bethesda", "CHANGELOG_COMMONMARK.txt"], check=True)
