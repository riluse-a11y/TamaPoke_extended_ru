# Pre-build: overlay the Cyrillic 5x7 font onto the installed GFX library, so
# CP1251 bytes 0xC0-0xFF render as А..я. Mirrors the README's manual cp step.
Import("env")
import os, shutil, glob

project = env["PROJECT_DIR"]
src = os.path.join(project, "tools", "glcdfont_ru.h")

# GFX Library for Arduino installs its font header here; name varies by version.
libdeps = env.subst("$PROJECT_LIBDEPS_DIR")
env_name = env.subst("$PIOENV")
patterns = [
    os.path.join(libdeps, env_name, "*GFX*Arduino*", "src", "font", "glcdfont.h"),
    os.path.join(libdeps, env_name, "GFX Library for Arduino", "src", "font", "glcdfont.h"),
]

targets = []
for p in patterns:
    targets += glob.glob(p)

if not os.path.isfile(src):
    print(f"[ru-font] WARNING: {src} not found; skipping overlay")
elif not targets:
    print("[ru-font] WARNING: GFX glcdfont.h not found yet (lib not installed?); skipping")
else:
    for t in targets:
        shutil.copyfile(src, t)
        print(f"[ru-font] overlaid Cyrillic font -> {t}")
