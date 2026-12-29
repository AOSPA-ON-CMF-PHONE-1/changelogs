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
| [`android_device_nothing_Tetris`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_device_nothing_Tetris) | `calcite` | [`7cda265`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_device_nothing_Tetris/commit/7cda265294ec08104c01e600d0d1dbe30e1ea4f6) | 2026-12-29 | Tetris: Replace LineageOS copyright headers with Paranoid Android 2026 and add README Copyright |
| [`android_device_nothing_Tetris-kernel`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_device_nothing_Tetris-kernel) | `calcite` | [`d503146`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_device_nothing_Tetris-kernel/commit/d503146046d90ccf5b31b3e3e4b6297dacbcff45) | 2026-12-29 | vendor_boot: Ship FocalTech touch and charger modules in recovery ramdisk |
| [`android_kernel_device_modules_6.1_nothing_mt6878`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_kernel_device_modules_6.1_nothing_mt6878) | `calcite` | [`3ef3670`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_kernel_device_modules_6.1_nothing_mt6878/commit/3ef3670c7ad643e8dbdbea35fcbfef55ec712d02) | 2026-12-15 | Initial bring-up for AOSPA in CMF Phone 1 |
| [`proprietary_vendor_nothing_Tetris`](https://github.com/AOSPA-ON-CMF-PHONE-1/proprietary_vendor_nothing_Tetris) | `calcite` | [`dbc5ae1`](https://github.com/AOSPA-ON-CMF-PHONE-1/proprietary_vendor_nothing_Tetris/commit/dbc5ae1d08739d8cbfcb6b578b6fcec6d4bf0c64) | 2026-12-15 | Initial bring-up for AOSPA in CMF Phone 1 |

### Hardware & HALs

| Repository | Branch | Latest Commit | Date | Summary |
| :--- | :--- | :--- | :--- | :--- |
| [`android_device_mediatek_sepolicy_vndr`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_device_mediatek_sepolicy_vndr) | `calcite` | [`258f9bb`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_device_mediatek_sepolicy_vndr/commit/258f9bb296696a36c937c5cb889d055744ac1ae8) | 2026-12-29 | sepolicy: Allow UFS_IOCTLCMD in fastbootd for MTK boot control |
| [`android_external_tinycompress`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_external_tinycompress) | `calcite` | [`be81387`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_external_tinycompress/commit/be81387baf262ac8f13bf542d6ef9793268f5292) | 2026-12-15 | Initial bring-up for AOSPA in CMF Phone 1 |
| [`android_hardware_mediatek`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_hardware_mediatek) | `calcite` | [`f442bc0`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_hardware_mediatek/commit/f442bc02d116f76dc4ab7c76896c7138abfa9992) | 2026-12-29 | mediatek: Replace LineageOS copyright headers with Paranoid Android 2026 |
| [`external_wpa_supplicant_8`](https://github.com/AOSPA-ON-CMF-PHONE-1/external_wpa_supplicant_8) | `calcite` | [`e94d896`](https://github.com/AOSPA-ON-CMF-PHONE-1/external_wpa_supplicant_8/commit/e94d8964f942544004a7228dee18921129107d13) | 2026-12-29 | wpa_supplicant_8: Disable QTI vendor AIDL and QCA driver flags on MediaTek |
| [`hardware_dolby`](https://github.com/AOSPA-ON-CMF-PHONE-1/hardware_dolby) | `calcite` | [`c364d0a`](https://github.com/AOSPA-ON-CMF-PHONE-1/hardware_dolby/commit/c364d0a0e48bfbd28c7037c0c4c7a53c5ec44354) | 2026-12-29 | dolby: Replace LineageOS copyright headers with Paranoid Android 2026 |
| [`hardware_lineage_compat`](https://github.com/AOSPA-ON-CMF-PHONE-1/hardware_lineage_compat) | `calcite` | [`bd135d0`](https://github.com/AOSPA-ON-CMF-PHONE-1/hardware_lineage_compat/commit/bd135d0deeaec6fe14ae51d96c022b7463663f03) | 2026-12-15 | Initial bring-up for AOSPA in CMF Phone 1 |

### System & Recovery

| Repository | Branch | Latest Commit | Date | Summary |
| :--- | :--- | :--- | :--- | :--- |
| [`android_vendor_aospa`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_vendor_aospa) | `calcite` | [`c53b25a`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_vendor_aospa/commit/c53b25ac2ba6b2c49af4c954d6777b9dac396457) | 2026-12-29 | package_name: Support unpacked target-files directory from otapackage |
| [`bootable_recovery`](https://github.com/AOSPA-ON-CMF-PHONE-1/bootable_recovery) | `calcite` | [`b410cce`](https://github.com/AOSPA-ON-CMF-PHONE-1/bootable_recovery/commit/b410cce4ba284424aabe0e7b883c9728145be5e9) | 2026-12-29 | recovery: Fix inverted stage check and add MediaTek /sdcard mount fallback |
| [`build_soong`](https://github.com/AOSPA-ON-CMF-PHONE-1/build_soong) | `calcite` | [`14a635d`](https://github.com/AOSPA-ON-CMF-PHONE-1/build_soong/commit/14a635d1350c0b9cd989d7097fe6a392a194832c) | 2026-12-15 | Initial bring-up for AOSPA in CMF Phone 1 |

### Manifest & Organization

| Repository | Branch | Latest Commit | Date | Summary |
| :--- | :--- | :--- | :--- | :--- |
| [`.github`](https://github.com/AOSPA-ON-CMF-PHONE-1/.github) | `main` | [`a9b924e`](https://github.com/AOSPA-ON-CMF-PHONE-1/.github/commit/a9b924ef99c92c7b8f55f68d202a3899f1622339) | 2026-12-29 | profile: Wire organization home page Latest Changes to changelogs bot |
| [`android_manifest`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_manifest) | `calcite` | [`63bc791`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_manifest/commit/63bc791b9a48011f2f2e899ca3283ce35c65f1b7) | 2026-12-29 | manifest: Replace private vendor/gms with MindTheGapps and update docs |

### Other Repositories

| Repository | Branch | Latest Commit | Date | Summary |
| :--- | :--- | :--- | :--- | :--- |
| [`instruction_nod`](https://github.com/AOSPA-ON-CMF-PHONE-1/instruction_nod) | `main` | [`657cb96`](https://github.com/AOSPA-ON-CMF-PHONE-1/instruction_nod/commit/657cb967b7879d8776ad1369c6ec4c34496f778d) | 2026-12-29 | Update PenguinOS_Tetris_Flashing_Instructions.md |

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
