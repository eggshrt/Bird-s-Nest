#!/usr/bin/env python3
"""Preview optional Claude links. Codex discovers this plugin directly."""
from pathlib import Path
import argparse

EXPOSED_SKILLS = ('skill-orchestrator', 'chinese-intent-clarifier', 'ai-script-breakdown', 'grill-me')

def setup_skill_links(*, apply=False, destination=None):
    root = Path(__file__).resolve().parents[1]
    destination = destination or Path.home() / '.claude' / 'skills'
    results = []
    for name in EXPOSED_SKILLS:
        source, target = root / 'skills' / name, destination / name
        if not (source / 'SKILL.md').is_file():
            raise FileNotFoundError(source)
        if target.is_symlink() or target.exists():
            results.append(f'Keep existing {target}')
        elif apply:
            destination.mkdir(parents=True, exist_ok=True)
            target.symlink_to(source, target_is_directory=True)
            results.append(f'Linked {target} -> {source}')
        else:
            results.append(f'Preview {target} -> {source}')
    return results

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--claude', action='store_true', help='Create missing Claude links only')
    for result in setup_skill_links(apply=parser.parse_args().claude):
        print(result)
