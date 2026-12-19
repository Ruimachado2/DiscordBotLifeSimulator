# Builds dist/LifeSimulator.exe: the offline terminal game, no Python needed to run it.
# Run from the project folder:  .\build_exe\build.ps1
.venv\Scripts\python.exe -m PyInstaller --noconfirm --clean --distpath dist --workpath build_exe\work build_exe\LifeSimulator.spec
