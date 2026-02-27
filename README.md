# nv_codec_headers 12.2.72.0 (Major v12)

VFX Platform 2025 compatible build package for nv_codec_headers.

## Package Information

- **Package Name**: nv_codec_headers
- **Version**: 12.2.72.0
- **Major Version**: 12
- **Repository**: vfxplatform-2025/nv_codec_headers-12
- **Description**: FFmpeg version of NVIDIA Video Codec SDK headers (ffnvcodec)

## Build Instructions

```bash
rez-build -i
```

## Package Structure

```
nv_codec_headers/
├── 12.2.72.0/
│   ├── package.py      # Rez package configuration
│   ├── rezbuild.py     # Build script
│   ├── get_source.sh   # Source download script
│   └── README.md       # This file
```

## Installation

When built with `install` target, installs to: `/core/Linux/APPZ/packages/nv_codec_headers/12.2.72.0`

## Version Strategy

This repository contains **Major Version 12** of nv_codec_headers. Different major versions are maintained in separate repositories:

- Major v12: `vfxplatform-2025/nv_codec_headers-12`

## VFX Platform 2025

This package is part of the VFX Platform 2025 initiative, ensuring compatibility across the VFX industry standard software stack.
