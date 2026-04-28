#!/usr/bin/env python3
"""Simulate common Unix shell commands using Python standard libraries."""

from pathlib import Path
import os
import shlex


def show_help() -> None:
    print(
        "Commands: pwd, ls [path], cd <path>, mkdir <path>, touch <file>, "
        "cat <file>, rm <file>, rmdir <dir>, help, exit"
    )


def list_path(path: str = ".") -> None:
    target = Path(path).expanduser()
    if not target.exists():
        print(f"ls: cannot access '{path}': no such file or directory")
        return
    if target.is_file():
        print(target.name)
        return
    for entry in sorted(target.iterdir(), key=lambda item: item.name.lower()):
        suffix = "/" if entry.is_dir() else ""
        print(f"{entry.name}{suffix}")


def main() -> None:
    print("Python Unix command simulator. Type 'help' for commands.")
    while True:
        try:
            parts = shlex.split(input(f"{Path.cwd()} $ "))
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not parts:
            continue

        command, args = parts[0], parts[1:]
        try:
            if command == "exit":
                break
            if command == "help":
                show_help()
            elif command == "pwd":
                print(Path.cwd())
            elif command == "ls":
                list_path(args[0] if args else ".")
            elif command == "cd":
                os.chdir(Path(args[0] if args else "~").expanduser())
            elif command == "mkdir":
                Path(args[0]).mkdir(parents=True, exist_ok=True)
            elif command == "touch":
                Path(args[0]).touch()
            elif command == "cat":
                print(Path(args[0]).read_text())
            elif command == "rm":
                Path(args[0]).unlink()
            elif command == "rmdir":
                Path(args[0]).rmdir()
            else:
                print(f"unknown command: {command}")
        except IndexError:
            print(f"{command}: missing operand")
        except OSError as exc:
            print(f"{command}: {exc}")


if __name__ == "__main__":
    main()
