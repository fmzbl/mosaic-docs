#!/usr/bin/env python3
"""Refresh or verify a Mosaic checkout's compile-time reference snapshot."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {
    'LANGUAGE.md': 'README.md',
    **{str(p.relative_to(ROOT)): str(p.relative_to(ROOT))
       for p in sorted((ROOT / 'docs').glob('*.md'))},
    'paper/category-paper.md': 'paper/category-paper.md',
    'paper/systems-paper.md': 'paper/systems-paper.md',
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mosaic', type=Path, help='implementation checkout')
    parser.add_argument('--check', action='store_true', help='report drift without writing')
    args = parser.parse_args()
    if not (args.mosaic / 'src/reference.rs').is_file():
        parser.error('expected a Mosaic implementation checkout')
    destination = args.mosaic / 'src/reference_docs'
    changed = []
    for source, target in SOURCES.items():
        data = (ROOT / source).read_bytes()
        output = destination / target
        if not output.is_file() or output.read_bytes() != data:
            changed.append(target)
            if not args.check:
                output.parent.mkdir(parents=True, exist_ok=True)
                output.write_bytes(data)
    manifest = {
        'repository': 'https://github.com/fmzbl/mosaic-docs',
        'files': {target: {'source': source,
                           'sha256': hashlib.sha256((ROOT / source).read_bytes()).hexdigest()}
                  for source, target in SOURCES.items()},
    }
    encoded = (json.dumps(manifest, indent=2, sort_keys=True) + '\n').encode()
    output = destination / 'manifest.json'
    if not output.is_file() or output.read_bytes() != encoded:
        changed.append('manifest.json')
        if not args.check:
            output.write_bytes(encoded)
    for name in changed:
        print(('differs: ' if args.check else 'updated: ') + name)
    if not changed:
        print('Reference snapshot matches editable sources.')
    return int(args.check and bool(changed))


if __name__ == '__main__':
    raise SystemExit(main())
