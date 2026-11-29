#!/usr/bin/env python3
"""Package a verified, edition-specific web export into the offline client."""
from pathlib import Path
import argparse
import hashlib
import html
import json
import os
import re
import shutil
import struct
import subprocess
from urllib.parse import urlsplit

from harmonyos_editions import (ROOT, load_edition, privacy_revision, snapshot_path,
                               verified_version, web_patches, write_json)


def build_metadata(edition, root=ROOT):
    snapshot = snapshot_path(edition, root)
    config = load_edition(edition, root)
    # Both exports resolve the static import; hashing it also invalidates Metro's
    # brand asset cache when the user revises the selected icon.
    icon = root / 'branding/yunzhi/app-icon.png'
    if not icon.is_file():
        raise ValueError(f'Missing store brand icon: {icon}')
    privacy_url = os.environ.get('EXPO_PUBLIC_HARMONYOS_PRIVACY_URL', '').strip()
    if privacy_url:
        parsed = urlsplit(privacy_url)
        if parsed.scheme != 'https' or not parsed.hostname or parsed.username or parsed.password:
            raise ValueError('EXPO_PUBLIC_HARMONYOS_PRIVACY_URL must be an HTTPS URL without credentials, or empty')
    return {
        'version': verified_version(edition, root),
        'commit': (snapshot / '.upstream-commit').read_text().strip(),
        'patchesSha256': hashlib.sha256(b''.join(
            patch.read_bytes() for patch in web_patches(snapshot, root)
        )).hexdigest(),
        'edition': edition,
        'bundleName': config['bundleName'],
        'displayName': config['displayName'],
        'brandIconSha256': hashlib.sha256(icon.read_bytes()).hexdigest(),
        'privacyUrl': privacy_url,
        'appFilingNumber': config.get('appFilingNumber', ''),
        'privacyRevision': privacy_revision(root) if edition == 'yunzhi' else '',
    }


def brand_export(target, config, root=ROOT):
    index = target / 'index.html'
    document = index.read_text()
    name = html.escape(config['displayName'], quote=True)
    document, count = re.subn(r'<title>[^<]*</title>', f'<title>{name}</title>', document)
    if count != 1:
        raise ValueError('Expected exactly one web document title')
    document = re.sub(r'(<meta\s+name="apple-mobile-web-app-title"\s+content=")[^"]*(")',
                      lambda match: match[1] + name + match[2], document)
    document = re.sub(r'<link\s+rel="icon"[^>]*>',
                      '<link rel="icon" type="image/png" href="/brand-icon.png"/>', document)
    index.write_text(document)
    icon = root / config['icon']
    data = icon.read_bytes()
    if data[:8] != b'\x89PNG\r\n\x1a\n':
        raise ValueError('Edition icon must be a PNG')
    width, height = struct.unpack('>II', data[16:24])
    for name in ['brand-icon.png', 'apple-touch-icon.png']:
        shutil.copyfile(icon, target / name)
    for name in ['favicon.ico', 'pwa-icon-192.png', 'pwa-icon-512.png']:
        (target / name).unlink(missing_ok=True)
    manifest_path = target / 'manifest.json'
    manifest = json.loads(manifest_path.read_text())
    manifest.update({
        'name': config['displayName'],
        'short_name': config['displayName'],
        'description': '连接自己的主机，管理 AI 编程任务、项目文件与终端。',
        'icons': [{'src': '/brand-icon.png', 'sizes': f'{width}x{height}', 'type': 'image/png'}],
    })
    write_json(manifest_path, manifest)


def bundle(edition, project=None, skip_build=False, root=ROOT):
    snapshot = snapshot_path(edition, root)
    source = snapshot / 'packages/app/dist'
    native_project = project or root / 'platform/harmonyos'
    target = native_project / 'entry/src/main/resources/rawfile/paseo'
    config = load_edition(edition, root)
    native_app = json.loads((native_project / 'AppScope/app.json5').read_text())['app']
    if native_app['bundleName'] != config['bundleName']:
        raise ValueError('Native project and web edition differ; prepare the matching native edition first')
    if not skip_build:
        subprocess.run(['bash', str(root / 'scripts/apply-paseo-web-patches.sh'), str(snapshot)], check=True)
    metadata = build_metadata(edition, root)
    if edition == 'yunzhi':
        native_brand = (native_project / 'entry/src/main/ets/config/AppBrand.ets').read_text()
        revision = re.search(r'APP_PRIVACY_REVISION:\s*string\s*=\s*"([0-9a-f]{64})";', native_brand)
        if not revision or revision[1] != metadata['privacyRevision']:
            raise ValueError('Native and web privacy revisions differ; prepare the native edition again')
    stamp = source / 'ohpaseo-build.json'
    if not skip_build:
        shutil.copyfile(root / 'branding/yunzhi/app-icon.png',
                        snapshot / 'packages/app/assets/images/harmonyos-yunzhi-icon.png')
        environment = os.environ.copy()
        environment['EXPO_PUBLIC_HARMONYOS_EDITION'] = edition
        environment['EXPO_PUBLIC_HARMONYOS_PRIVACY_URL'] = metadata['privacyUrl']
        environment['EXPO_PUBLIC_HARMONYOS_APP_FILING_NUMBER'] = metadata['appFilingNumber']
        # Expo inlines EXPO_PUBLIC values, so clear transforms when switching the
        # application identity. An export from the other edition is never reusable.
        if source.is_dir():
            shutil.rmtree(source)
        subprocess.run(['npm', 'run', 'build:web', '--workspace=@getpaseo/app', '--', '--clear'],
                       cwd=snapshot, env=environment, check=True)
        write_json(stamp, metadata)
    elif not stamp.is_file() or json.loads(stamp.read_text()) != metadata:
        raise ValueError('Web export is stale, unverified, or for another edition; rebuild without OHPASEO_SKIP_WEB_BUILD=1')
    if not (source / 'index.html').is_file():
        raise ValueError('Build upstream first: npm run build:web --workspace=@getpaseo/app')
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(source, target, ignore=shutil.ignore_patterns('*.map', '*.br', '*.gz'))
    if edition == 'yunzhi':
        brand_export(target, config, root)
    index = target / 'index.html'
    document = index.read_text()
    if '<head>' not in document:
        raise ValueError('Web export is missing its head element')
    index.write_text(document.replace('<head>', '<head><script src="/__native/capabilities.js"></script>', 1))
    print(f'Bundled {config["displayName"]} web UI ({edition}): {len(list(target.rglob("*")))} entries')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--edition', choices=['paseo', 'yunzhi'], default='paseo')
    parser.add_argument('--project', type=Path)
    args = parser.parse_args()
    try:
        bundle(args.edition, args.project, os.environ.get('OHPASEO_SKIP_WEB_BUILD') == '1')
    except ValueError as error:
        raise SystemExit(str(error)) from error
