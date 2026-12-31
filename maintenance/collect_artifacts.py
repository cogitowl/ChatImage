#!/usr/bin/env python3
"""Stage installable jars only, excluding named development and smoke jars."""
import argparse
import hashlib
import json
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def collect(target, output):
    project = ROOT / target['path']
    loader = target['loader']
    if loader not in ('fabric', 'quilt'):
        raise ValueError(f'Loader is outside the maintained scope: {loader}')
    if target['path'].startswith('modern/'):
        folder = project / 'build/libs'
        suffix = f"+{target['target']}+{loader}"
    else:
        folder = ROOT / 'ChatImage-jar' / (ROOT / 'version.txt').read_text().strip()
        suffix = f"+{target['target']}+{loader}"
    candidates = [p for p in folder.glob('ChatImage-*' + suffix + '.jar') if not p.name.startswith('ChatImage-smoke-')]
    if len(candidates) != 1:
        raise RuntimeError(f"Expected one installable jar for {loader} {target['target']}: {candidates}")
    source = candidates[0]
    metadata = 'fabric.mod.json'
    with zipfile.ZipFile(source) as archive:
        names = set(archive.namelist())
        required = {metadata, 'io/github/kituin/chatimage/ChatImage.class'}
        if not required <= names:
            raise RuntimeError(f'Incomplete release jar {source.name}: missing {required - names}')
        if any(n.startswith('io/github/cogitowl/chatimage/') for n in names):
            raise RuntimeError('Smoke code must not be included in a release jar')
        mod = json.loads(archive.read(metadata))
        for entry in mod.get('mixins', []):
            config = entry if isinstance(entry, str) else entry['config']
            mixins = json.loads(archive.read(config))
            for environment in ('mixins', 'client', 'server'):
                for mixin in mixins.get(environment, []):
                    class_path = f"{mixins['package']}.{mixin}".replace('.', '/') + '.class'
                    if class_path not in names:
                        raise RuntimeError(f'{source.name}: {config} refers to missing class {class_path}')
    output.mkdir(parents=True, exist_ok=True)
    destination = output / source.name
    shutil.copy2(source, destination)
    digest = hashlib.sha256(destination.read_bytes()).hexdigest()
    destination.with_suffix('.jar.sha256').write_text(f'{digest}  {destination.name}\n')
    return destination

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--loader', required=True, choices=['fabric', 'quilt'])
    parser.add_argument('--target', required=True)
    parser.add_argument('--output', type=Path, default=ROOT / 'dist')
    args = parser.parse_args()
    targets = json.loads((ROOT / 'maintenance/targets.json').read_text())['targets']
    target = next(t for t in targets if t['loader'] == args.loader and t['target'] == args.target)
    print(collect(target, args.output))
