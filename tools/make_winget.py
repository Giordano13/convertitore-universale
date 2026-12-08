"""Write the WinGet manifests for a published setup.

Run after the release EXE is online, then propose the folder to
https://github.com/microsoft/winget-pkgs (see docs/PUBBLICAZIONE.md).
"""
from pathlib import Path
import argparse, hashlib, sys
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'app'))
from version import VERSION

PACKAGE = 'Giordano13.ConvertitoreUniversale'
REPO = 'https://github.com/Giordano13/convertitore-universale'
SCHEMA = '1.6.0'
TAGS = ['converter', 'convertitore', 'pdf', 'ocr', 'image', 'video', 'audio', 'ffmpeg', 'italiano']


def header(kind):
    return (f'# yaml-language-server: $schema=https://aka.ms/winget-manifest.{kind}.{SCHEMA}.schema.json\n')


def manifests(installer, url, version=VERSION):
    digest = hashlib.sha256(Path(installer).read_bytes()).hexdigest().upper()
    common = f'PackageIdentifier: {PACKAGE}\nPackageVersion: {version}\n'
    tags = ''.join(f'- {tag}\n' for tag in TAGS)
    return {
        f'{PACKAGE}.yaml': header('version') + common +
            f'DefaultLocale: it-IT\nManifestType: version\nManifestVersion: {SCHEMA}\n',
        f'{PACKAGE}.installer.yaml': header('installer') + common +
            'InstallerType: inno\nScope: user\nInstallModes:\n- interactive\n- silent\n- silentWithProgress\n'
            'UpgradeBehavior: install\nMinimumOSVersion: 10.0.17763.0\n'
            f'ProductCode: \'{{993E4741-9230-4BFE-AB3B-4A559A5BC8BA}}_is1\'\n'
            f'Installers:\n- Architecture: x64\n  InstallerUrl: {url}\n  InstallerSha256: {digest}\n'
            f'ManifestType: installer\nManifestVersion: {SCHEMA}\n',
        f'{PACKAGE}.locale.it-IT.yaml': header('defaultLocale') + common +
            'PackageLocale: it-IT\nPublisher: Giordano Maffione\n'
            f'PublisherUrl: https://github.com/Giordano13\nPackageName: Convertitore Universale\nPackageUrl: {REPO}\n'
            f'License: AGPL-3.0-only\nLicenseUrl: {REPO}/blob/main/LICENSE\n'
            'ShortDescription: Converti immagini, PDF, documenti, audio e video sul tuo computer, senza caricare nulla online.\n'
            'Description: >-\n  Convertitore gratuito e open source per Windows: immagini, foto RAW, PDF (unisci, dividi, comprimi, OCR),\n'
            '  Word, Excel, audio, video, archivi e sottotitoli. Elaborazione locale, interfaccia in italiano e inglese.\n'
            f'Tags:\n{tags}ReleaseNotesUrl: {REPO}/releases/tag/v{version}\n'
            f'ManifestType: defaultLocale\nManifestVersion: {SCHEMA}\n',
        f'{PACKAGE}.locale.en-US.yaml': header('locale') + common +
            'PackageLocale: en-US\nPublisher: Giordano Maffione\nPackageName: Universal Converter\n'
            'ShortDescription: Convert images, PDFs, documents, audio and video on your computer, without uploading anything.\n'
            f'Tags:\n{tags}ManifestType: locale\nManifestVersion: {SCHEMA}\n',
    }


def write(installer, url, output=None, version=VERSION):
    folder = Path(output or ROOT / 'output' / 'winget') / PACKAGE[0].lower() / 'Giordano13' / 'ConvertitoreUniversale' / version
    folder.mkdir(parents=True, exist_ok=True)
    for name, text in manifests(installer, url, version).items():
        (folder / name).write_text(text, encoding='utf-8')
    return folder


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--installer', required=True)
    parser.add_argument('--url', default=None, help='URL pubblico del setup (predefinito: release GitHub)')
    parser.add_argument('--output')
    args = parser.parse_args()
    url = args.url or f'{REPO}/releases/download/v{VERSION}/ConvertitoreUniversale-Setup-{VERSION}.exe'
    print(write(args.installer, url, args.output))
