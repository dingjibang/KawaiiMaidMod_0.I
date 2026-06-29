![LOGO](utils/intro.png)
## kawaiimaidmod / kawaiimaidmod+ for CDDA 0.I stable
Upgraded from the final version of `KawaiiMaidMod v2.7.4 231106` and compatible with the [CDDA 0.I stable release](https://github.com/CleverRaven/Cataclysm-DDA/releases/tag/0.I).

## Introduction
- This is a CDDA mod from Japan, featuring cute outfits and cool weapons such as maid uniforms, sailor suits, school swimsuits (sukumizu), wedding dresses, and more (?). Dress up yourself or your companions, hehehe.
- The original mod stopped updating in 2020 and became incompatible with the latest CDDA mod format. I have ported it to work again.
- Added `Chinese` and `English` translations, while the `original Japanese` text is preserved.

## How to Use
- Select your language below, then place the `KawaiiMaidMod` and `KawaiiMaidMod+` folders into the `data/mods` directory of your CDDA installation, and restart the game.

| Language         | Link              |
|------------------|-------------------|
| 日本語           | [Link](/ja-JP)    |
| English          | [Link](/en-US)    |
| Simplified Chinese | [Link](/zh-CN)  |

## Notes
- Since I could not contact the original author, I have not obtained official permission. If this causes any issues, please contact me and I will remove it.
- Original author's Google Drive: [https://drive.google.com/drive/folders/1EHPazdmx9to86IWN7zxkvFjPiUmsFGZl](https://drive.google.com/drive/folders/1EHPazdmx9to86IWN7zxkvFjPiUmsFGZl)
- This upgrade may be somewhat sloppy. Since I had never made a CDDA mod before, I spent half the night reading other mods' JSON formats and the CDDA source code to cobble together an upgrade of the old JSON format. I removed some unsupported `flag`s like `FANCY`. Additionally, the latest mod format requires precise units for item volume and weight; out of laziness I just changed them to `ml` and `g`. It doesn't really affect anything, and if you find it unrealistic you can adjust it yourself. But the main reason was to get the tilesets working. Balance? ...maybe later.jpg
- If a mysterious error pops up when launching the game, just ignore it. Basic testing shows no issues. Whatever, too lazy to fix, hahaha.

## Tools
- The `utils` folder contains a hastily written JSON upgrade tool and translation tool. For details, see [utils/README.md](utils/README.md).

## License
- The original author of this mod is `ramentenpura`. I only did the porting and translation. All copyrights belong to the original author.