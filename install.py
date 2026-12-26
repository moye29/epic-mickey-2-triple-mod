#!/usr/bin/env python3
"""Epic Mickey 2 triple-mod installer: Chinese + 60 FPS + local co-op.

Prerequisites (install in this order, links in README.md):
  1. Chinese localization by newbility (installs onto the stock game)
  2. 60 FPS unlock by Roskud (its DEM2.exe is required below)

This installer then:
  - checks DEM2.exe is the 60 FPS build (the co-op DLL in this package
    has its built-in exe check pointed at that build)
  - rebuilds packfiles/UIhud.pak into the merged Chinese + co-op HUD
  - applies em2coop's VCDIFF to InputMappings.xml (player 2 actions)
  - installs the co-op proxy binkw32.dll, keeping the game's own DLL
    as binkw32_real.dll
Every file it touches is first copied to TripleMod_backup/ in the game
folder. Nothing is downloaded; no game file leaves your machine.

  python3 install.py <game folder>
The game folder is the one containing DEM2.exe, e.g.
  Windows:    C:\\Program Files (x86)\\Steam\\steamapps\\common\\Disney Epic Mickey 2
  Steam Deck: ~/.steam/steam/steamapps/common/Disney Epic Mickey 2
"""
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'tools'))
import build_merged_uihud  # noqa: E402

FPS_EXE_SHA = '5c476da678b55b5f2736f57f17aeba8916db8f0a56e9698b1a9723f879d8d530'
STOCK_BINK_SHA = 'd3cffc9349c13b196a9f893bb6ed184db8148237b68a749c005b0f6dd882cc79'
OUR_BINK_SHA = 'd5aa81a7ea933958c699b590469c9d2d729b36e58675fd5e0d9ec864716c309e'
MERGED_UIHUD_SHA = build_merged_uihud.MERGED_SHA
STOCK_INPUT_SHA = '135cb10d7ac17aaab12c4bc95e25946649193caf365196332279d4400558321a'
COOP_INPUT_SHA = '21b365bc1c875f4a9829498a64b2380965ec1cb2f0769ad8dae9d966bb38d6bf'


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def backup(game, rel):
    dst = game / 'TripleMod_backup' / rel
    if not dst.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(game / rel, dst)
        print(f'  backed up {rel}')


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    game = Path(sys.argv[1]).expanduser()
    exe = game / 'DEM2.exe'
    if not exe.exists():
        sys.exit(f'DEM2.exe not found in {game} - point me at the game folder')
    digest = sha256(exe)
    if digest != FPS_EXE_SHA:
        sys.exit(f'DEM2.exe SHA-256 is {digest}\n'
                 'The co-op DLL in this package only accepts the 60 FPS '
                 'build by Roskud.\nInstall the Chinese localization first, '
                 'then the 60 FPS unlock, then run this again.')
    print('DEM2.exe: 60 FPS build confirmed')

    uihud = game / 'packfiles' / 'UIhud.pak'
    if sha256(uihud) == MERGED_UIHUD_SHA:
        print('UIhud.pak: already merged, skipped')
    else:
        backup(game, 'packfiles/UIhud.pak')
        tmp = uihud.with_suffix('.pak.tmp')
        build_merged_uihud.build(str(uihud), str(tmp))
        shutil.move(str(tmp), str(uihud))
        print('UIhud.pak: merged (Chinese HUD + co-op HUD)')

    inputs = game / 'InputMappings.xml'
    if sha256(inputs) == COOP_INPUT_SHA:
        print('InputMappings.xml: already co-op, skipped')
    elif sha256(inputs) == STOCK_INPUT_SHA:
        backup(game, 'InputMappings.xml')
        tmp = inputs.with_suffix('.xml.tmp')
        subprocess.run([sys.executable, str(ROOT / 'tools' / 'apply_vcdiff.py'),
                        str(inputs),
                        str(ROOT / 'patches' / 'InputMappings.xml.vcdiff'),
                        str(tmp)], check=True)
        if sha256(tmp) != COOP_INPUT_SHA:
            tmp.unlink()
            sys.exit('InputMappings.xml patch did not verify, aborted')
        shutil.move(str(tmp), str(inputs))
        print('InputMappings.xml: co-op patch applied')
    else:
        sys.exit('InputMappings.xml has an unexpected SHA-256; restore the '
                 'stock file (Steam verify integrity) and run again')

    bink = game / 'binkw32.dll'
    real = game / 'binkw32_real.dll'
    if sha256(bink) == OUR_BINK_SHA and real.exists():
        print('binkw32.dll: co-op proxy already installed, skipped')
    elif sha256(bink) == STOCK_BINK_SHA:
        backup(game, 'binkw32.dll')
        if real.exists():
            sys.exit('binkw32_real.dll already exists but is not the '
                     'expected setup; sort it out manually, nothing changed '
                     'for the DLL step')
        bink.rename(real)
        shutil.copy2(ROOT / 'binkw32.dll', bink)
        print('binkw32.dll: co-op proxy installed, original kept as '
              'binkw32_real.dll')
    else:
        sys.exit('binkw32.dll has an unexpected SHA-256; restore the stock '
                 'file (Steam verify integrity) and run again')
    shutil.copy2(ROOT / 'em2coop.ini', game / 'em2coop.ini')

    cfg = game / 'ConfigFiles.ini'
    if cfg.exists() and 'LockedFrameRate' in cfg.read_text(errors='ignore'):
        print('ConfigFiles.ini: present (frame-rate lines are set by the '
              '60 FPS unlock)')
    print('\nDone. Launch the game: Chinese UI, 60 FPS, and player 2 can '
          'drop in with a second controller by pressing Start while '
          'Oswald is on screen.')


if __name__ == '__main__':
    main()
