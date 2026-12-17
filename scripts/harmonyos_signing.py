"""Read public HarmonyOS Profile metadata, never private signing keys."""
import json
import subprocess

from harmonyos_editions import ROOT


def read_profile(path, config, require_release=False):
    result = subprocess.run(
        ['openssl', 'cms', '-verify', '-noverify', '-inform', 'DER', '-in', str(path)],
        capture_output=True,
    )
    try:
        payload = json.loads(result.stdout)
    except ValueError as error:
        raise ValueError('Cannot inspect the selected application Profile metadata') from error
    bundle = payload.get('bundle-info', {})
    if result.returncode or bundle.get('bundle-name') != config['bundleName']:
        raise ValueError('Signing Profile does not belong to the selected application bundle')
    if require_release and payload.get('type') != 'release':
        raise ValueError('A release Profile is required. A debug Profile cannot sign a release APP.')
    return payload


def check_public_key(payload):
    """Reject known incompatible profiles and reuse of the AppGallery key."""
    # Check the Developer ID designation in the console as well. A release
    # profile alone does not establish eligibility for local PC installation.
    distribution = payload.get('app-distribution-type', '')
    if distribution in {'app_gallery', 'inhouse', 'crowdtesting', 'internaltesting'} or distribution.startswith('enterprise'):
        raise ValueError('Local PC installation requires a Developer ID Profile, not a store or enterprise Profile')
    certificate = payload['bundle-info'].get('distribution-certificate', '')
    key = subprocess.run(['openssl', 'x509', '-pubkey', '-noout'],
                         input=certificate, text=True, capture_output=True)
    if key.returncode or not key.stdout.strip():
        raise ValueError('Missing or invalid distribution certificate in the release Profile')
    store = json.loads((ROOT / 'distribution/huawei/yunzhi/signing-request.json').read_text())
    if key.stdout.strip() == store['publicKeyPem'].strip():
        raise ValueError('Public releases must use a different signing key from AppGallery')
