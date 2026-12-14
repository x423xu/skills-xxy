#!/usr/bin/env python3
"""Allocate a per-run output directory based on the active Codex skill."""

import argparse
import os
import tempfile
from pathlib import Path


def output_dir(skill_file: Path, cwd: Path) -> Path:
    # Preserve the install path when the skill folder is a symlink.
    skill_file = Path(os.path.abspath(skill_file.expanduser()))
    if skill_file.name != 'SKILL.md' or not skill_file.is_file():
        raise ValueError('Use the actual SKILL.md path reported by Codex.')

    home = Path.home()
    codex_home = Path(os.environ.get('CODEX_HOME') or home / '.codex').expanduser()
    installed_in = skill_file.parent.parent
    user_locations = (home / '.agents/skills', codex_home / 'skills')
    if any(installed_in.resolve() == location.resolve() for location in user_locations):
        return Path(tempfile.mkdtemp(prefix='paper-method-refiner-')).resolve()

    if installed_in.name != 'skills' or installed_in.parent.name != '.agents':
        raise ValueError('Cannot determine the install scope from the active skill path.')
    install_root = installed_in.parent.parent.resolve()
    current = cwd.resolve()
    if install_root not in (current, *current.parents):
        raise ValueError('The active project skill is not installed in this project.')

    # Select the enclosing Git root, or the .agents owner for non-Git projects.
    root = next((folder for folder in (install_root, *install_root.parents)
                 if (folder / '.git').is_dir() or (folder / '.git').is_file()), install_root)
    base = root / '.artifacts'
    destination = base / '.paper-method-refiner'
    for directory in (base, destination):
        if not directory.exists() and not directory.is_symlink():
            try:
                directory.mkdir()
            except FileExistsError:
                pass  # Another invocation may have created it concurrently.
        if directory.is_symlink() or not directory.is_dir():
            raise ValueError(f'Not a regular directory: {directory}')
    return Path(tempfile.mkdtemp(prefix='run-', dir=destination))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--skill-file', required=True, type=Path,
                        help='Path to the SKILL.md actually loaded by Codex')
    args = parser.parse_args()
    try:
        print(output_dir(args.skill_file, Path.cwd()))
    except (OSError, ValueError) as exc:
        parser.exit(1, f'{exc}\n')


if __name__ == '__main__':
    main()
