# -*- coding: utf-8 -*-
name = "nv_codec_headers"
version = "12.2.72.0"
authors = ["NVIDIA", "FFmpeg"]
description = "FFmpeg version of NVIDIA Video Codec SDK headers (ffnvcodec)"

build_requires = [
    "make-4.4",
]

build_command = "python {root}/rezbuild.py {install}"

def commands():
    env.NV_CODEC_HEADERS_ROOT = "{root}"
    env.CMAKE_PREFIX_PATH.append("{root}")
    env.PKG_CONFIG_PATH.prepend("{root}/lib/pkgconfig")
    env.CPATH.prepend("{root}/include")
