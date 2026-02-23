# -*- coding: utf-8 -*-
import os
import sys
import subprocess
import shutil
import importlib.util

def run(cmd, cwd=None):
    print(f"[RUN] {cmd}")
    subprocess.run(cmd, shell=True, cwd=cwd, check=True)

def clean(path):
    if os.path.exists(path):
        print(f"[CLEAN] Removing {path}")
        shutil.rmtree(path, ignore_errors=True)

def get_pkg_info():
    here = os.path.dirname(__file__)
    pkg_path = os.path.join(here, "package.py")
    spec = importlib.util.spec_from_file_location("pkg", pkg_path)
    pkg = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pkg)
    return getattr(pkg, "name", "unknown"), getattr(pkg, "version", "unknown")

def build(source_path, build_path, targets):
    name, version = get_pkg_info()
    install_root = f"/core/Linux/APPZ/packages/{name}/{version}"

    src_dir = os.path.join(source_path, "source", f"nv-codec-headers-n{version}")

    # 소스 클론/체크아웃
    if not os.path.isdir(src_dir):
        run(
            f"git clone --branch n{version} --depth 1 "
            f"https://git.videolan.org/git/ffmpeg/nv-codec-headers.git "
            f"nv-codec-headers-n{version}",
            cwd=os.path.join(source_path, "source"),
        )

    if "install" in targets:
        clean(install_root)
        os.makedirs(install_root, exist_ok=True)

    # make install (헤더 복사 + pkgconfig 생성만 수행)
    run(f"make PREFIX={install_root} install", cwd=src_dir)

    if "install" in targets:
        pkg_src = os.path.join(os.path.dirname(__file__), "package.py")
        pkg_dst = os.path.join(install_root, "package.py")
        print(f"Copying package.py -> {pkg_dst}")
        shutil.copy(pkg_src, pkg_dst)

    print(f"{name} {version} build & install completed: {install_root}")

if __name__ == "__main__":
    build(
        source_path=os.environ["REZ_BUILD_SOURCE_PATH"],
        build_path=os.environ["REZ_BUILD_PATH"],
        targets=sys.argv[1:]
    )
