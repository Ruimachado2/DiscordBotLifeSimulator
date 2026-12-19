# PyInstaller recipe for the offline game. Build with build_exe/build.ps1.
from pathlib import Path

from PyInstaller.utils.hooks import collect_submodules

root = Path(SPECPATH).parent

# Cards are found by scanning folders, so PyInstaller can't see them: list
# every module, and ship the .py files too because the scan looks for files.
hidden = collect_submodules("events") + collect_submodules("engine") + collect_submodules("playtester")
datas = [(str(root / "stories"), "stories")]
for file in (root / "events").rglob("*.py"):
    datas.append((str(file), str(Path("events") / file.parent.relative_to(root / "events"))))

a = Analysis(
    [str(root / "exe_launcher.py")],
    pathex=[str(root)],
    datas=datas,
    hiddenimports=hidden + ["yaml", "database"] + collect_submodules("database"),
    excludes=["discord", "apscheduler", "tkinter"],
)
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, a.binaries, a.datas, [], name="LifeSimulator", console=True, upx=False)
