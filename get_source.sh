#!/bin/bash
VERSION="12.2.72.0"
cd "$(dirname "$0")/source"
git clone --branch "n${VERSION}" --depth 1 \
    https://git.videolan.org/git/ffmpeg/nv-codec-headers.git \
    "nv-codec-headers-n${VERSION}"
echo "Done: nv-codec-headers n${VERSION}"
