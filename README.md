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
| [`android_device_nothing_Tetris`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_device_nothing_Tetris) | `calcite` | [`901367d`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_device_nothing_Tetris/commit/901367d79e7334f7f2ff51c57b4494b162f83498) | 2026-12-29 | Tetris: sepolicy: Label vendor.display.disable_rounded_corner as vendor_display_notch_prop |
| [`android_device_nothing_Tetris-kernel`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_device_nothing_Tetris-kernel) | `calcite` | [`d503146`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_device_nothing_Tetris-kernel/commit/d503146046d90ccf5b31b3e3e4b6297dacbcff45) | 2026-12-29 | vendor_boot: Ship FocalTech touch and charger modules in recovery ramdisk |
| [`android_kernel_device_modules_6.1_nothing_mt6878`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_kernel_device_modules_6.1_nothing_mt6878) | `calcite` | [`3ef3670`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_kernel_device_modules_6.1_nothing_mt6878/commit/3ef3670c7ad643e8dbdbea35fcbfef55ec712d02) | 2026-12-15 | Initial bring-up for AOSPA in CMF Phone 1 |
| [`proprietary_vendor_nothing_Tetris`](https://github.com/AOSPA-ON-CMF-PHONE-1/proprietary_vendor_nothing_Tetris) | `calcite` | [`dbc5ae1`](https://github.com/AOSPA-ON-CMF-PHONE-1/proprietary_vendor_nothing_Tetris/commit/dbc5ae1d08739d8cbfcb6b578b6fcec6d4bf0c64) | 2026-12-15 | Initial bring-up for AOSPA in CMF Phone 1 |

### Hardware & HALs

| Repository | Branch | Latest Commit | Date | Summary |
| :--- | :--- | :--- | :--- | :--- |
| [`android_device_mediatek_sepolicy_vndr`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_device_mediatek_sepolicy_vndr) | `calcite` | [`258f9bb`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_device_mediatek_sepolicy_vndr/commit/258f9bb296696a36c937c5cb889d055744ac1ae8) | 2026-12-29 | sepolicy: Allow UFS_IOCTLCMD in fastbootd for MTK boot control |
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
| [`android_manifest`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_manifest) | `calcite` | [`ce33cc3`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_manifest/commit/ce33cc33916ceb8cc54ebaf0d87a3eef980de2cc) | 2026-12-29 | manifest: Default Tetris.xml to clean upstream AOSPA vendor (aospa-calcite) and add OTA docs |

### Other Repositories

| Repository | Branch | Latest Commit | Date | Summary |
| :--- | :--- | :--- | :--- | :--- |
| [`instruction_nod`](https://github.com/AOSPA-ON-CMF-PHONE-1/instruction_nod) | `main` | [`657cb96`](https://github.com/AOSPA-ON-CMF-PHONE-1/instruction_nod/commit/657cb967b7879d8776ad1369c6ec4c34496f778d) | 2026-12-29 | Update PenguinOS_Tetris_Flashing_Instructions.md |
| [`OTA`](https://github.com/AOSPA-ON-CMF-PHONE-1/OTA) | `main` | [`55ff04a`](https://github.com/AOSPA-ON-CMF-PHONE-1/OTA/commit/55ff04adbcb56e894a4e2aed96abafb7f720c776) | 2026-12-29 | ota: Remove compiled __pycache__ artifacts and add .gitignore |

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
