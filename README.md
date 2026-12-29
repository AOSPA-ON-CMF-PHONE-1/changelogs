# AOSPA-ON-CMF-PHONE-1 Changelogs

[![Update Changelogs](https://github.com/AOSPA-ON-CMF-PHONE-1/changelogs/actions/workflows/update-changelog.yml/badge.svg)](https://github.com/AOSPA-ON-CMF-PHONE-1/changelogs/actions/workflows/update-changelog.yml)

Automated organization-wide changelog hub for **AOSPA / Penguin OS on Nothing CMF Phone 1 (`Tetris`, MT6878)**.
Managed by a single `github-actions[bot]` codebase controlling both [`AOSPA-ON-CMF-PHONE-1/changelogs`](https://github.com/AOSPA-ON-CMF-PHONE-1/changelogs) and the organization home page [`AOSPA-ON-CMF-PHONE-1/.github`](https://github.com/AOSPA-ON-CMF-PHONE-1/.github).

## Quick Links

- [Full Organization Changelog (`CHANGELOG.md`)](CHANGELOG.md)
- [Latest Update (`changelogs/latest.md`)](changelogs/latest.md)
- [Organization Home Page](https://github.com/AOSPA-ON-CMF-PHONE-1)

## Repository Status

### Device & Kernel

| Repository | Branch | Latest Commit | Date | Summary |
| :--- | :--- | :--- | :--- | :--- |
| [`android_device_nothing_Tetris`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_device_nothing_Tetris) | `calcite` | [`23dec03`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_device_nothing_Tetris/commit/23dec03f525627becdef597ca7a007dbee82ca17) | 2026-12-29 | Tetris: Integrate standalone vendor/nothing/camera and unset forced video EIS |
| [`android_device_nothing_Tetris-kernel`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_device_nothing_Tetris-kernel) | `calcite` | [`d503146`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_device_nothing_Tetris-kernel/commit/d503146046d90ccf5b31b3e3e4b6297dacbcff45) | 2026-12-29 | vendor_boot: Ship FocalTech touch and charger modules in recovery ramdisk |
| [`android_kernel_device_modules_6.1_nothing_mt6878`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_kernel_device_modules_6.1_nothing_mt6878) | `calcite` | [`3ef3670`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_kernel_device_modules_6.1_nothing_mt6878/commit/3ef3670c7ad643e8dbdbea35fcbfef55ec712d02) | 2026-12-15 | Initial bring-up for AOSPA in CMF Phone 1 |
| [`proprietary_vendor_nothing_Tetris`](https://github.com/AOSPA-ON-CMF-PHONE-1/proprietary_vendor_nothing_Tetris) | `calcite` | [`7ef02a2`](https://github.com/AOSPA-ON-CMF-PHONE-1/proprietary_vendor_nothing_Tetris/commit/7ef02a23bf600ad437f718e088b47f05f8b027e0) | 2026-12-29 | Tetris: Update libntcamselector.so with AI moon vendor tag support |

### Hardware & HALs

| Repository | Branch | Latest Commit | Date | Summary |
| :--- | :--- | :--- | :--- | :--- |
| [`android_device_mediatek_sepolicy_vndr`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_device_mediatek_sepolicy_vndr) | `calcite` | [`a26802b`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_device_mediatek_sepolicy_vndr/commit/a26802b7eee2c2ef405b5f948221c9bbb4089008) | 2026-12-29 | sepolicy_vndr: Label IISPModule/internal/1 as mtk_hal_isphal_service for Enforcing priv_app access |
| [`android_external_tinycompress`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_external_tinycompress) | `calcite` | [`be81387`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_external_tinycompress/commit/be81387baf262ac8f13bf542d6ef9793268f5292) | 2026-12-15 | Initial bring-up for AOSPA in CMF Phone 1 |
| [`android_hardware_mediatek`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_hardware_mediatek) | `calcite` | [`4121373`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_hardware_mediatek/commit/4121373f0c9af71e457e6bc355a75e22f7d389d2) | 2026-12-29 | usb: gadget: Create mtk_rndis.gs4 after vendor_dlkm modules load and fix os_desc/ncm.gs9 perms |
| [`external_wpa_supplicant_8`](https://github.com/AOSPA-ON-CMF-PHONE-1/external_wpa_supplicant_8) | `calcite` | [`586425b`](https://github.com/AOSPA-ON-CMF-PHONE-1/external_wpa_supplicant_8/commit/586425b002976b4a63640badf8e90a6ba6b75052) | 2026-12-29 | hostapd: ctrl_iface: Avoid mkdir/rmdir on existing init-managed ctrl_iface dir |
| [`hardware_dolby`](https://github.com/AOSPA-ON-CMF-PHONE-1/hardware_dolby) | `calcite` | [`acc3124`](https://github.com/AOSPA-ON-CMF-PHONE-1/hardware_dolby/commit/acc3124d2cc5d3d9bcb01fa7df41e8e08d2f523f) | 2026-12-29 | DolbyAtmos: Add Equalizer314 Studio DSP, expanded Volume tab, UI customization, and Maintainer page |
| [`hardware_lineage_compat`](https://github.com/AOSPA-ON-CMF-PHONE-1/hardware_lineage_compat) | `calcite` | [`bd135d0`](https://github.com/AOSPA-ON-CMF-PHONE-1/hardware_lineage_compat/commit/bd135d0deeaec6fe14ae51d96c022b7463663f03) | 2026-12-15 | Initial bring-up for AOSPA in CMF Phone 1 |

### System & Recovery

| Repository | Branch | Latest Commit | Date | Summary |
| :--- | :--- | :--- | :--- | :--- |
| [`android_vendor_aospa`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_vendor_aospa) | `calcite` | [`b8090ed`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_vendor_aospa/commit/b8090eda4d78a61e689963e0c9e36cfe77e88ba5) | 2026-12-29 | aospa-target: Avoid Dialer/GoogleDialer mutual override deadlock while keeping PrebuiltBugle |
| [`bootable_recovery`](https://github.com/AOSPA-ON-CMF-PHONE-1/bootable_recovery) | `calcite` | [`b410cce`](https://github.com/AOSPA-ON-CMF-PHONE-1/bootable_recovery/commit/b410cce4ba284424aabe0e7b883c9728145be5e9) | 2026-12-29 | recovery: Fix inverted stage check and add MediaTek /sdcard mount fallback |
| [`build_soong`](https://github.com/AOSPA-ON-CMF-PHONE-1/build_soong) | `calcite` | [`14a635d`](https://github.com/AOSPA-ON-CMF-PHONE-1/build_soong/commit/14a635d1350c0b9cd989d7097fe6a392a194832c) | 2026-12-15 | Initial bring-up for AOSPA in CMF Phone 1 |

### Manifest & Organization

| Repository | Branch | Latest Commit | Date | Summary |
| :--- | :--- | :--- | :--- | :--- |
| [`.github`](https://github.com/AOSPA-ON-CMF-PHONE-1/.github) | `main` | [`2935302`](https://github.com/AOSPA-ON-CMF-PHONE-1/.github/commit/29353023415d160ce8710b97e5dc50e21a8f5b91) | 2026-12-29 | profile: Update GMS reference from MindTheGapps to PixelOS GMS |
| [`android_manifest`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_manifest) | `calcite` | [`bcfa05c`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_manifest/commit/bcfa05c83b151ce8ffa0ca4cf56de5e4a3b6b4d7) | 2026-12-29 | manifest: Add standalone vendor/nothing/camera (Nothing Camera) |

### Other Repositories

| Repository | Branch | Latest Commit | Date | Summary |
| :--- | :--- | :--- | :--- | :--- |
| [`instruction_nod`](https://github.com/AOSPA-ON-CMF-PHONE-1/instruction_nod) | `main` | [`657cb96`](https://github.com/AOSPA-ON-CMF-PHONE-1/instruction_nod/commit/657cb967b7879d8776ad1369c6ec4c34496f778d) | 2026-12-29 | Update PenguinOS_Tetris_Flashing_Instructions.md |
| [`OTA`](https://github.com/AOSPA-ON-CMF-PHONE-1/OTA) | `main` | [`55ff04a`](https://github.com/AOSPA-ON-CMF-PHONE-1/OTA/commit/55ff04adbcb56e894a4e2aed96abafb7f720c776) | 2026-12-29 | ota: Remove compiled __pycache__ artifacts and add .gitignore |
| [`proprietary_vendor_nothing_camera`](https://github.com/AOSPA-ON-CMF-PHONE-1/proprietary_vendor_nothing_camera) | `calcite` | [`0d32297`](https://github.com/AOSPA-ON-CMF-PHONE-1/proprietary_vendor_nothing_camera/commit/0d32297b1b39f096c24b790b70f273c8f6a78429) | 2026-12-29 | camera: Import deduplicated Nothing Camera (NtCam v1.23) as standalone vendor/nothing/camera |

## Dated Snapshots

- [2026-12-29](changelogs/2026-12-29.md)

## How the Bot Works

- Changelogs workflow: [`.github/workflows/update-changelog.yml`](.github/workflows/update-changelog.yml)
- Org home page reusable workflow: [`.github/workflows/sync-org-profile.yml`](.github/workflows/sync-org-profile.yml)
- Generator: [`scripts/generate_changelog.py`](scripts/generate_changelog.py)
- Polls all public repositories in `AOSPA-ON-CMF-PHONE-1` every 6 hours, updates `CHANGELOG.md`, `README.md`, `changelogs/latest.md`, and dated snapshots in this repository, and keeps the **Latest Changes** table on the [`AOSPA-ON-CMF-PHONE-1`](https://github.com/AOSPA-ON-CMF-PHONE-1) home page synced automatically via `github-actions[bot]`.
- Zero PATs or manual secrets required (uses GitHub's native short-lived `GITHUB_TOKEN`).

## Copyright

```
Copyright (C) 2026 Paranoid Android

SPDX-License-Identifier: Apache-2.0
```
