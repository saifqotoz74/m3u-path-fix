# m3u-path-fix

Rewrites track paths in `.m3u` / `.m3u8` playlists so they work on another device (for example a phone). It swaps the old location prefix for a new one and turns `\` into `/`. Comment lines (`#EXTINF...`) are not touched. Originals are saved as `.bak`.

**Problem (Reddit):** [I am brand new to basic programming and looking for some advice](https://www.reddit.com/r/AskProgramming/comments/1y5065t/i_am_brand_new_to_basic_programming_and_looking/) (r/AskProgramming): "turn location X to Y and switch \\ to /" on exported playlists.

## Use
```
python3 m3u_path_fix.py --old "D:\Music" --new "/storage/emulated/0/Music" --folder . --dry-run
python3 m3u_path_fix.py --old "D:\Music" --new "/storage/emulated/0/Music" --folder .
```
Run with `--dry-run` first. The prefix match ignores case. Paths that do not start with the old prefix only get the slash change. No install needed, Python 3 only. To make a single double-click file: `pyinstaller --onefile m3u_path_fix.py`.

## Test
`python3 -m unittest -v`
