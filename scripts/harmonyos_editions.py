"""Shared, non-secret identity for the two HarmonyOS build editions."""
import argparse
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent


def load_edition(edition, root=ROOT):
    editions = json.loads((root / 'branding/editions.json').read_text())
    if edition not in editions:
        raise ValueError('Unknown HarmonyOS edition; use paseo or yunzhi')
    return editions[edition]


def snapshot_path(edition, root=ROOT):
    return root / 'runtime' / load_edition(edition, root)['snapshot']


def source_version(source):
    return json.loads((source / 'packages/app/package.json').read_text())['version']


def verified_version(edition, root=ROOT):
    config = load_edition(edition, root)
    source = snapshot_path(edition, root)
    version = source_version(source)
    if version != config['version'] or (source / '.upstream-commit').read_text().strip() != config['upstreamCommit']:
        raise ValueError(f'Source snapshot does not match the {edition} release')
    return version


def web_patches(source, root=ROOT):
    version = source_version(source)
    if not re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+', version):
        raise ValueError(f'Invalid stable version: {version!r}')
    folder = root / 'web/patches'
    patches = {p.name: p for p in folder.glob('*.patch')}
    patches.update({p.name: p for p in (folder / version).glob('*.patch')})
    return [patches[name] for name in sorted(patches)]


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def privacy_revision(root=ROOT):
    policy = snapshot_path('yunzhi', root) / 'packages/app/src/constants/harmonyos-privacy-policy.ts'
    source = policy.read_text()
    revision = re.search(r'export const HARMONYOS_PRIVACY_REVISION\s*=\s*"([0-9a-f]{64})";', source)
    text = re.search(r'const STORE_PRIVACY_POLICY\s*=\s*("(?:\\.|[^"\\])*");', source)
    if not revision or not text:
        raise ValueError('The offline privacy policy must export its text and SHA-256 revision')
    digest = hashlib.sha256(json.loads(text[1]).encode()).hexdigest()
    if revision[1] != digest:
        raise ValueError('Offline privacy revision does not match the policy text; regenerate it before building')
    return digest


def app_brand_source(edition, config, policy_revision=''):
    values = {
        'APP_EDITION': edition,
        'APP_NAME': config['displayName'],
        'APP_BUNDLE_NAME': config['bundleName'],
        'APP_PUSH_ACTION': config['pushAction'],
        'APP_PRIVACY_REVISION': policy_revision,
    }
    return '// Generated from branding/editions.json and the verified offline privacy policy.\n' + ''.join(
        f'export const {key}: string = {json.dumps(value, ensure_ascii=False)};\n'
        for key, value in values.items()
    )

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('edition', choices=['paseo', 'yunzhi'])
    parser.add_argument('field', choices=['snapshot', 'upstreamCommit', 'version'])
    args = parser.parse_args()
    print(snapshot_path(args.edition) if args.field == 'snapshot'
          else load_edition(args.edition)[args.field])
