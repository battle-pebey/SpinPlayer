# Spin Player

A Windows `.exe` that launches fullscreen, stays fullscreen, loops an MP3, and shows a photo spinning.

- **Exit:** hold `Esc` for 3 seconds (Alt+F4 / close are ignored).
- **Swap media:** replace `assets/music.mp3` and `assets/photo.png`, keeping the names.

## Get the .exe
1. Push this repo to GitHub.
2. Open **Actions → Build EXE** (it runs on every push to `main`).
3. Download `SpinPlayer-windows` from the run's Artifacts.

Tag a release (`git tag v1.0 && git push --tags`) to publish the exe on the Releases page.

## Build locally (Windows)
Install Python 3.12, then run `build.bat`. Output: `dist\SpinPlayer.exe`.
