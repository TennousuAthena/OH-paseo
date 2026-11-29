#!/usr/bin/env python3
"""Sync the selected native project to its verified upstream release."""
import argparse
import json
from pathlib import Path
import re

from harmonyos_editions import ROOT, load_edition, verified_version


def sync_version(root=ROOT, edition='paseo', project=None):
    version = verified_version(edition, root)
    config = load_edition(edition, root)
    native_project = project or (root / 'platform/harmonyos' if edition == 'paseo'
                                 else root / 'artifacts/build' / edition)
    target = native_project / 'AppScope/app.json5'
    text = target.read_text()
    if json.loads(text)['app']['bundleName'] != config['bundleName']:
        raise ValueError('Select a native project prepared for this edition')
    # Preserve source formatting and unrelated application fields.
    text, names = re.subn(r'("versionName"\s*:\s*)"[^"]*"',
                          lambda m: m[1] + json.dumps(version), text)
    text, codes = re.subn(r'("versionCode"\s*:\s*)\d+',
                          lambda m: m[1] + str(config['versionCode']), text)
    if names != 1 or codes != 1:
        raise ValueError('Expected exactly one versionName and versionCode')
    if text != target.read_text():
        target.write_text(text)
    return version


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--edition', choices=['paseo', 'yunzhi'], default='paseo')
    parser.add_argument('--project', type=Path)
    args = parser.parse_args()
    print(sync_version(edition=args.edition, project=args.project))
