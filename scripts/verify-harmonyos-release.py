#!/usr/bin/env python3
"""Check the two public OH-Paseo assets locally and print hashes for release notes."""
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import tempfile
import zipfile

from harmonyos_editions import ROOT, load_edition, web_patches, snapshot_path
from harmonyos_signing import check_public_key, read_profile

STUDIO = Path('/Applications/DevEco-Studio.app/Contents')
SDK = Path(os.environ.get('DEVECO_SDK_HOME') or STUDIO / 'sdk')


def sign_tool(*args):
    return subprocess.run([
        STUDIO / 'jbr/Contents/Home/bin/java', '-jar',
        SDK / 'default/openharmony/toolchains/lib/hap-sign-tool.jar', *args,
    ], capture_output=True, text=True)


def check_signature(path, config, signed):
    with tempfile.TemporaryDirectory() as temp:
        profile = Path(temp) / 'profile.p7b'
        result = sign_tool('verify-app', '-inFile', path, '-outCertChain',
                           Path(temp) / 'cert.cer', '-outProfile', profile)
        if not signed:
            if result.returncode == 0 or 'No Hap Signing Block' not in result.stderr + result.stdout:
                raise ValueError('Could not confirm that the standalone HAP is unsigned')
            return
        if result.returncode or not profile.is_file():
            raise ValueError('APP signature verification failed')
        if sign_tool('verify-profile', '-inFile', profile, '-outFile', Path(temp) / 'result.json').returncode:
            raise ValueError('APP Profile verification failed')
        check_public_key(read_profile(profile, config, require_release=True))


def check_hap(source, config):
    with zipfile.ZipFile(source) as hap:
        app = json.loads(hap.read('module.json'))['app']
        expected = dict(bundleName=config['bundleName'], versionName=config['version'],
                        versionCode=config['versionCode'], buildMode='release', debug=False)
        if any(app.get(key) != value for key, value in expected.items()):
            raise ValueError('Unexpected HAP identity, version or build mode')
        if hap.testzip():
            raise ValueError('Damaged HAP')
        prefix = 'resources/rawfile/paseo/'
        web = json.loads(hap.read(prefix + 'ohpaseo-build.json'))
        patches = web_patches(snapshot_path('paseo'))
        digest = hashlib.sha256(b''.join(p.read_bytes() for p in patches)).hexdigest()
        if (web['commit'], web['patchesSha256'], web['edition']) != (config['upstreamCommit'], digest, 'paseo'):
            raise ValueError('Unexpected web snapshot or patches')
        return {name: hashlib.sha256(hap.read(name)).digest()
                for name in hap.namelist() if name.startswith(prefix)}


def verify():
    config = load_edition('paseo')
    base = f"{config['artifactName']}-{config['version']}-universal-release"
    hap = ROOT / 'artifacts' / (base + '-unsigned.hap')
    app = ROOT / 'artifacts' / (base + '.app')
    for path in (hap, app):
        if not path.is_file():
            raise ValueError(f'Missing release asset: {path.name}')
    check_signature(hap, config, signed=False)
    check_signature(app, config, signed=True)
    with zipfile.ZipFile(app) as pack:
        entries = [name for name in pack.namelist() if name.endswith('.hap')]
        if len(entries) != 1:
            raise ValueError('Expected one entry HAP in the OH-Paseo APP')
        if check_hap(hap, config) != check_hap(io.BytesIO(pack.read(entries[0])), config):
            raise ValueError('Web assets differ between the HAP and APP')
    for path in (hap, app):
        print(hashlib.sha256(path.read_bytes()).hexdigest(), path.name, sep='  ')


if __name__ == '__main__':
    try:
        verify()
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as error:
        raise SystemExit(f'Release check failed: {error}')
