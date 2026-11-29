#!/usr/bin/env python3
"""Recognize an applied patch chain without changing the verified snapshot."""
from pathlib import Path
import argparse
import os
import shutil
import subprocess
import sys
import tempfile

from harmonyos_editions import web_patches


def chain_is_applied(source, patches):
    # Later patches can edit earlier hunks. Reverse checks must run sequentially
    # against a disposable copy; independent --reverse --check calls are wrong.
    with tempfile.TemporaryDirectory(prefix='ohpaseo-patch-check-') as directory:
        temporary = Path(directory)
        environment = os.environ.copy()
        environment['GIT_CEILING_DIRECTORIES'] = str(temporary.parent)
        paths = set()
        for patch in patches:
            stats = subprocess.run(['git', 'apply', '--numstat', '-z', str(patch)],
                                   cwd=temporary, env=environment, capture_output=True, check=True)
            for record in stats.stdout.decode().split('\0'):
                if not record:
                    continue
                fields = record.split('\t', 2)
                if len(fields) != 3:
                    return False
                path = Path(fields[2])
                if not str(path) or path.is_absolute() or '..' in path.parts:
                    return False
                paths.add(path)
        for path in paths:
            original = source / path
            if original.is_file():
                (temporary / path).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(original, temporary / path)
        for patch in reversed(patches):
            result = subprocess.run(['git', 'apply', '--reverse', str(patch)],
                                    cwd=temporary, env=environment, capture_output=True)
            if result.returncode:
                return False
        return True


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('--applied-count', action='store_true')
    parser.add_argument('--list', action='store_true')
    args = parser.parse_args()
    patches = web_patches(args.source)
    if not patches:
        parser.error('No HarmonyOS patches found')
    if args.list:
        print('\n'.join(str(p) for p in patches))
        sys.exit(0)
    if args.applied_count:
        for count in range(len(patches), 0, -1):
            if chain_is_applied(args.source, patches[:count]):
                print(count)
                break
        else:
            print(0)
    else:
        sys.exit(0 if chain_is_applied(args.source, patches) else 1)
