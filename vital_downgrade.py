"""Make newer Vital presets load in an older version.

  python vital_downgrade.py            convert (asks for folders on first run)
  python vital_downgrade.py --setup    change the folders or target version
  python vital_downgrade.py --dry-run  get summary of what would happen

Original presets are never changed. Every preset is copied to the output
folder: edited if it is too new for your Vital, unchanged otherwise.
Presets already in the output folder are skipped; delete one there to redo it.
Needs Python 3.8+.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

CONFIG = Path(__file__).resolve().with_name("vital_downgrade_config.json")
DEFAULT_TARGET = "1.0.7"
# Matches only the version fields, so the rest of the preset stays identical.
FIELD = re.compile(r'("(?:synth_version|version)"\s*:\s*")(\d+(?:\.\d+)*)(")')


def parse(version):
    """'1.0.10' -> (1, 0, 10), so versions compare as numbers."""
    parts = [int(p) for p in version.split(".")]
    while parts and parts[-1] == 0:
        parts.pop()
    return tuple(parts)


def ask_path(question, current):
    hint = f" [{current}]" if current else ""
    while True:
        text = input(f"{question}{hint}: ").strip().strip("\"'")
        if not text and current:
            return Path(current)
        if text:
            path = Path(text).expanduser()
            if os.name != "nt" and not path.exists():
                # Folders dragged into a Mac terminal arrive as "My\ Presets"
                path = Path(re.sub(r"\\(.)", r"\1", text)).expanduser()
            return path.resolve()


def setup(old):
    print("Setup (press Enter to keep a value shown in [brackets])\n")
    while True:
        source = ask_path("Folder with the presets to check", old.get("input"))
        if source.is_dir():
            break
        print("  That folder doesn't exist, try again.")
    while True:
        output = ask_path("Folder for the edited presets", old.get("output"))
        if output == source:
            print("  This must be a different folder, so your originals stay safe.")
        elif output.exists() and not output.is_dir():
            print("  That is a file, not a folder.")
        else:
            break
    current = old.get("target", DEFAULT_TARGET)
    while True:
        target = input(f"Your Vital version [{current}]: ").strip() or current
        if re.fullmatch(r"[0-9]+(\.[0-9]+)+", target):
            break
        print("  Write it like 1.0.7")
    config = {"input": str(source), "output": str(output), "target": target}
    CONFIG.write_text(json.dumps(config, indent=2), encoding="utf-8")
    print(f"\nSaved to {CONFIG}\n")
    return config


def load_config():
    try:
        config = json.loads(CONFIG.read_text(encoding="utf-8"))
        return config if isinstance(config, dict) else {}
    except (OSError, ValueError):
        return {}


def downgrade(text, target):
    """Return (new text, newest version replaced), or (text, None) if fine."""
    limit, found = parse(target), []

    def swap(match):
        if parse(match[2]) <= limit:
            return match[0]
        found.append(match[2])
        return match[1] + target + match[3]

    new = FIELD.sub(swap, text)
    return new, max(found, key=parse) if found else None


def run(config, dry_run):
    source, output = Path(config["input"]), Path(config["output"])
    target = config["target"]
    if not source.is_dir():
        sys.exit(f"Can't find {source}\nRun again with --setup to change it.")

    print(f"Checking: {source}\nOutput:   {output}\nTarget:   {target}\n")
    presets = [p for p in sorted(source.rglob("*"))
               if p.suffix.lower() == ".vital" and p.is_file() and output not in p.parents]
    converted = fine = existing = failed = 0

    for path in presets:
        name = path.relative_to(source)
        try:
            text = path.read_bytes().decode("utf-8")
            data = json.loads(text)
            if not isinstance(data, dict) or "synth_version" not in data:
                raise ValueError("no synth_version, not a Vital preset?")
            new, was = downgrade(text, target)
            destination = output / name
            if destination.exists():
                existing += 1
                continue
            json.loads(new)  # make sure the result is still valid
            if not dry_run:
                destination.parent.mkdir(parents=True, exist_ok=True)
                temp = destination.with_name(destination.name + ".tmp")
                temp.write_bytes(new.encode("utf-8"))
                os.replace(temp, destination)
            if was is None:
                fine += 1
                print(f"  {'WOULD COPY' if dry_run else 'COPIED'}  {name}  (unchanged)")
            else:
                converted += 1
                print(f"  {'WOULD CONVERT' if dry_run else 'CONVERTED'}  {name}  ({was} -> {target})")
        except (OSError, ValueError, RecursionError) as error:
            failed += 1
            print(f"  FAILED  {name}  ({error})")

    print(f"\n{len(presets)} presets checked")
    print(f"  {converted} {'to be converted' if dry_run else 'converted'}")
    print(f"  {fine} correct version ({'to be copied' if dry_run else 'copied'} unchanged)")
    print(f"  {existing} already in the output folder (skipped)")
    print(f"  {failed} failed")


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(errors="replace")
    parser = argparse.ArgumentParser(description="Make newer Vital presets load in an older Vital.")
    parser.add_argument("--setup", action="store_true", help="change folders or target version")
    parser.add_argument("--dry-run", action="store_true", help="list changes without writing presets")
    args = parser.parse_args()
    config = load_config()
    if args.setup or not all(config.get(k) for k in ("input", "output", "target")):
        config = setup(config)
        if args.setup:
            print("Run the script again without --setup to convert.")
            return
    run(config, args.dry_run)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nCancelled.")