#!/usr/bin/env python3
"""Create an isolated native project; never rewrite the original app identity."""
import argparse
import json
import os
from pathlib import Path
import shutil

from harmonyos_signing import check_public_key, read_profile
from harmonyos_editions import ROOT, app_brand_source, load_edition, privacy_revision, write_json


def signing_configuration(path, config, require_release=False):
    try:
        profile = json.loads(path.read_text())
    except ValueError as error:
        raise ValueError('The selected signing configuration must be valid JSON') from error
    application = profile.get('app', {})
    products = [product for product in application.get('products', []) if product.get('name') == 'default']
    if len(products) != 1 or not products[0].get('signingConfig'):
        raise ValueError('The default product must select a signing configuration')
    selected = products[0]['signingConfig']
    configurations = application.get('signingConfigs', [])
    active = [item for item in configurations if item.get('name') == selected]
    if len(active) != 1:
        raise ValueError('Expected exactly one selected signing configuration')
    for item in configurations:
        material = item.get('material', {})
        for field in ['certpath', 'profile', 'storeFile']:
            if not material.get(field):
                raise ValueError(f'Signing configuration is missing {field}')
            original = Path(material[field]).expanduser()
            resolved = original if original.is_absolute() else path.parent / original
            if not resolved.is_file():
                raise ValueError(f'Signing {field} file does not exist')
            material[field] = str(resolved.resolve())
    payload = read_profile(active[0]['material']['profile'], config, require_release)
    if require_release and config['bundleName'] == load_edition('paseo')['bundleName']:
        check_public_key(payload)
        # Staging needs only the selected public signing identity.
        application['signingConfigs'] = active
    return profile


def prepare(edition, signing, stage_paseo=False, root=ROOT, build_mode='debug'):
    config = load_edition(edition, root)
    source = root / 'platform/harmonyos'
    if edition == 'paseo' and not stage_paseo:
        return source

    # build-hap prepares/applies the full patch chain before staging. Reading
    # the checked-out policy lets native and web share the exact consent hash.
    policy_revision = privacy_revision(root) if edition == 'yunzhi' else ''

    icon = root / config['icon']
    if not icon.is_file():
        raise ValueError(f'Missing edition icon: {icon}')
    signing_profile = None
    signing_data = None
    if signing == 'signed':
        if edition == 'paseo' and build_mode == 'release':
            configured = os.environ.get('OHPASEO_PUBLIC_BUILD_PROFILE')
            signing_profile = Path(configured).expanduser() if configured else (
                Path.home() / '.ohos/config/ohpaseo-public-release/build-profile.json5'
            )
            if not signing_profile.is_file():
                raise ValueError('Missing OH-Paseo public release signing configuration. '
                                 'Set OHPASEO_PUBLIC_BUILD_PROFILE to the dedicated build profile.')
            if signing_profile.resolve() == (source / 'build-profile.json5').resolve():
                raise ValueError('Use a separate build profile for public releases')
        elif edition == 'paseo':
            signing_profile = source / 'build-profile.json5'
        else:
            configured = os.environ.get('OHPASEO_BUILD_PROFILE')
            signing_profile = Path(configured).expanduser() if configured else (
                root / 'certs/build-profile.yunzhi.json'
            )
            if signing_profile.resolve() == (source / 'build-profile.json5').resolve():
                raise ValueError('The store edition must use its own signing profile')
        if not signing_profile.is_file():
            raise ValueError(
                'A separate store signing profile is required. Set OHPASEO_BUILD_PROFILE '
                'or create certs/build-profile.yunzhi.json; use unsigned for local package checks.'
            )
        signing_data = signing_configuration(signing_profile.resolve(), config,
                                             build_mode == 'release')

    target = root / 'artifacts/build' / edition
    if target.exists():
        shutil.rmtree(target)

    def ignore(directory, names):
        excluded = {'.idea', '.hvigor', '.cxx', 'build', 'libs', '__pycache__'}
        if Path(directory) == source:
            excluded.add('build-profile.json5')
        if Path(directory).name == 'rawfile':
            excluded.add('paseo')
        return [name for name in names if name in excluded or name.startswith('wecode-cpp.db')]

    shutil.copytree(source, target, ignore=ignore, symlinks=True)
    build_profile = signing_data or json.loads((source / 'build-profile.example.json5').read_text())
    for product in build_profile['app']['products']:
        if product['name'] == 'default':
            product.setdefault('output', {})['artifactName'] = config['artifactName']
    app_path = target / 'AppScope/app.json5'
    app = json.loads(app_path.read_text())
    app['app'].update({
        'bundleName': config['bundleName'], 'vendor': config['vendor'], 'icon': '$media:app_icon',
        'versionCode': config['versionCode'], 'versionName': config['version'],
    })
    write_json(app_path, app)
    for path in [target / 'AppScope/resources/base/element/string.json',
                 target / 'entry/src/main/resources/base/element/string.json']:
        resources = json.loads(path.read_text())
        for resource in resources['string']:
            if resource['name'] in ['app_name', 'EntryAbility_label']:
                resource['value'] = config['displayName']
            elif resource['name'] in ['module_desc', 'EntryAbility_desc']:
                resource['value'] = config['displayName'] + '远程开发客户端'
        write_json(path, resources)
    for folder in [target / 'AppScope/resources/base/media',
                   target / 'entry/src/main/resources/base/media']:
        for name in ['paseo_icon.png', 'foreground.png', 'background.png', 'layered_image.json']:
            (folder / name).unlink(missing_ok=True)
        shutil.copyfile(icon, folder / 'app_icon.png')

    module_path = target / 'entry/src/main/module.json5'
    module = json.loads(module_path.read_text())
    for ability in module['module']['abilities']:
        ability['icon'] = '$media:app_icon'
        ability['startWindowIcon'] = '$media:app_icon'
        for skill in ability.get('skills', []):
            skill['actions'] = [config['pushAction'] if action == 'moe.kiwi.ohpaseo.PUSH_OPEN'
                                else action for action in skill.get('actions', [])]
    if edition == 'yunzhi':
        module['module']['requestPermissions'] = [
            permission for permission in module['module']['requestPermissions']
            if permission['name'] != 'ohos.permission.MICROPHONE'
        ]
    write_json(module_path, module)
    brand = target / 'entry/src/main/ets/config/AppBrand.ets'
    brand.write_text(app_brand_source(edition, config, policy_revision))

    if edition == 'yunzhi':
        # The old native feasibility probes are not part of the shipped product.
        write_json(target / 'entry/src/main/resources/base/profile/main_pages.json',
                   {'src': ['pages/Paseo']})
        for name in ['Index.ets', 'WebProbe.ets']:
            (target / 'entry/src/main/ets/pages' / name).unlink(missing_ok=True)
        for directory in ['entry/src/main/cpp', 'entry/src/main/resources/rawfile/probe']:
            shutil.rmtree(target / directory, ignore_errors=True)
        native_profile_path = target / 'entry/build-profile.json5'
        native_profile = json.loads(native_profile_path.read_text())
        native_profile['buildOption'].pop('externalNativeOptions', None)
        native_profile['buildOption'].pop('nativeLib', None)
        write_json(native_profile_path, native_profile)
    staged_profile = target / 'build-profile.json5'
    if signing_data:
        staged_profile.touch(mode=0o600, exist_ok=False)
    write_json(staged_profile, build_profile)
    return target


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('edition', choices=['paseo', 'yunzhi'])
    parser.add_argument('signing', choices=['signed', 'unsigned'])
    parser.add_argument('--stage-paseo', action='store_true')
    parser.add_argument('--build-mode', choices=['debug', 'release'], default='debug')
    args = parser.parse_args()
    try:
        print(prepare(args.edition, args.signing, args.stage_paseo, build_mode=args.build_mode))
    except ValueError as error:
        raise SystemExit(str(error)) from error
