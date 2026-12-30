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
| [`android_device_nothing_Tetris`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_device_nothing_Tetris) | `calcite` | [`a8567c3`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_device_nothing_Tetris/commit/a8567c37c46dbe72fcb8477cdb34e90cf95393ef) | 2026-12-29 | Tetris: Polish TetrisParts UI, icons, overlays, and sensor branding |
| [`android_device_nothing_Tetris-kernel`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_device_nothing_Tetris-kernel) | `calcite` | [`d503146`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_device_nothing_Tetris-kernel/commit/d503146046d90ccf5b31b3e3e4b6297dacbcff45) | 2026-12-29 | vendor_boot: Ship FocalTech touch and charger modules in recovery ramdisk |
| [`android_kernel_device_modules_6.1_nothing_mt6878`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_kernel_device_modules_6.1_nothing_mt6878) | `calcite` | [`3ef3670`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_kernel_device_modules_6.1_nothing_mt6878/commit/3ef3670c7ad643e8dbdbea35fcbfef55ec712d02) | 2026-12-15 | Initial bring-up for AOSPA in CMF Phone 1 |
| [`proprietary_vendor_nothing_camera`](https://github.com/AOSPA-ON-CMF-PHONE-1/proprietary_vendor_nothing_camera) | `calcite` | [`e51d20c`](https://github.com/AOSPA-ON-CMF-PHONE-1/proprietary_vendor_nothing_camera/commit/e51d20ccfa986254e8fe48ac9ee074a463b43765) | 2026-12-29 | camera: sepolicy: Fix Nothing Camera HAL and app denials |
| [`proprietary_vendor_nothing_Tetris`](https://github.com/AOSPA-ON-CMF-PHONE-1/proprietary_vendor_nothing_Tetris) | `calcite` | [`51e266f`](https://github.com/AOSPA-ON-CMF-PHONE-1/proprietary_vendor_nothing_Tetris/commit/51e266fabedd5133fbacc721b4a866b840c830a0) | 2026-12-29 | Tetris: Expose camera ANC and ISPHAL libs in public.libraries.txt |

### Hardware & HALs

| Repository | Branch | Latest Commit | Date | Summary |
| :--- | :--- | :--- | :--- | :--- |
| [`android_device_mediatek_sepolicy_vndr`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_device_mediatek_sepolicy_vndr) | `calcite` | [`db5757a`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_device_mediatek_sepolicy_vndr/commit/db5757a84bbbbb35374dbf224a0f27c182931319) | 2026-12-29 | sepolicy: Label IISPModule as mtk_hal_isphal_service |
| [`android_external_tinycompress`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_external_tinycompress) | `calcite` | [`be81387`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_external_tinycompress/commit/be81387baf262ac8f13bf542d6ef9793268f5292) | 2026-12-15 | Initial bring-up for AOSPA in CMF Phone 1 |
| [`android_hardware_mediatek`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_hardware_mediatek) | `calcite` | [`f6916c8`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_hardware_mediatek/commit/f6916c8cbb63479748b10a6ae8b64076e581e95e) | 2026-12-29 | usb: gadget: Create mtk_rndis.gs4 after modules load |
| [`external_wpa_supplicant_8`](https://github.com/AOSPA-ON-CMF-PHONE-1/external_wpa_supplicant_8) | `calcite` | [`7038c34`](https://github.com/AOSPA-ON-CMF-PHONE-1/external_wpa_supplicant_8/commit/7038c345a6385a53648bae0b11d7aa21fa119142) | 2026-12-29 | hostapd: Skip mkdir/rmdir on existing ctrl_iface dir |
| [`hardware_dolby`](https://github.com/AOSPA-ON-CMF-PHONE-1/hardware_dolby) | `calcite` | [`f035db6`](https://github.com/AOSPA-ON-CMF-PHONE-1/hardware_dolby/commit/f035db627ef3af490d11e4fc10b3816cd2214e04) | 2026-12-29 | DolbyAtmos: Complete Equalizer 314 Studio and polish About UI |
| [`hardware_lineage_compat`](https://github.com/AOSPA-ON-CMF-PHONE-1/hardware_lineage_compat) | `calcite` | [`bd135d0`](https://github.com/AOSPA-ON-CMF-PHONE-1/hardware_lineage_compat/commit/bd135d0deeaec6fe14ae51d96c022b7463663f03) | 2026-12-15 | Initial bring-up for AOSPA in CMF Phone 1 |

### System & Recovery

| Repository | Branch | Latest Commit | Date | Summary |
| :--- | :--- | :--- | :--- | :--- |
| [`android_vendor_aospa`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_vendor_aospa) | `calcite` | [`5fb997f`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_vendor_aospa/commit/5fb997f6d5c127a323a0e4bece0f3b331af42a92) | 2026-12-29 | Tetris: Add Nothing Camera |
| [`bootable_recovery`](https://github.com/AOSPA-ON-CMF-PHONE-1/bootable_recovery) | `calcite` | [`b410cce`](https://github.com/AOSPA-ON-CMF-PHONE-1/bootable_recovery/commit/b410cce4ba284424aabe0e7b883c9728145be5e9) | 2026-12-29 | recovery: Fix inverted stage check and add MediaTek /sdcard mount fallback |
| [`build_soong`](https://github.com/AOSPA-ON-CMF-PHONE-1/build_soong) | `calcite` | [`14a635d`](https://github.com/AOSPA-ON-CMF-PHONE-1/build_soong/commit/14a635d1350c0b9cd989d7097fe6a392a194832c) | 2026-12-15 | Initial bring-up for AOSPA in CMF Phone 1 |

### Manifest & Organization

| Repository | Branch | Latest Commit | Date | Summary |
| :--- | :--- | :--- | :--- | :--- |
| [`.github`](https://github.com/AOSPA-ON-CMF-PHONE-1/.github) | `main` | [`ebc6a0d`](https://github.com/AOSPA-ON-CMF-PHONE-1/.github/commit/ebc6a0d13a26f44269dbc08448503fc167fe8eb5) | 2026-12-29 | bot: Use off-peak cron schedule and scope bot guard to push events |
| [`android_manifest`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_manifest) | `calcite` | [`d3f46fd`](https://github.com/AOSPA-ON-CMF-PHONE-1/android_manifest/commit/d3f46fdd0d49d89a41d97339714fc39c11e49671) | 2026-12-29 | manifest: Add vendor/nothing/camera |

### Other Repositories

| Repository | Branch | Latest Commit | Date | Summary |
| :--- | :--- | :--- | :--- | :--- |
| [`instruction_nod`](https://github.com/AOSPA-ON-CMF-PHONE-1/instruction_nod) | `main` | [`657cb96`](https://github.com/AOSPA-ON-CMF-PHONE-1/instruction_nod/commit/657cb967b7879d8776ad1369c6ec4c34496f778d) | 2026-12-29 | Update PenguinOS_Tetris_Flashing_Instructions.md |
| [`OTA`](https://github.com/AOSPA-ON-CMF-PHONE-1/OTA) | `main` | [`6ec3d41`](https://github.com/AOSPA-ON-CMF-PHONE-1/OTA/commit/6ec3d415dda78e367303714c795eb3550fca274f) | 2026-12-29 | ota: Remove __pycache__ and add .gitignore |
| [`Penguinos_OTA`](https://github.com/AOSPA-ON-CMF-PHONE-1/Penguinos_OTA) | `main` | [`1198b61`](https://github.com/AOSPA-ON-CMF-PHONE-1/Penguinos_OTA/commit/1198b61b86b1a11cbf14dd3bdf2c1421a0904cdd) | 2026-12-14 | Merge pull request #14 from ronardnx/giulia-20261214 |

## Dated Snapshots

- [2026-12-30](changelogs/2026-12-30.md)
- [2026-12-29](changelogs/2026-12-29.md)

## How the Bot Works

- Changelogs workflow: [`.github/workflows/update-changelog.yml`](.github/workflows/update-changelog.yml)
- Org home page reusable workflow: [`.github/workflows/sync-org-profile.yml`](.github/workflows/sync-org-profile.yml)
- Generator: [`scripts/generate_changelog.py`](scripts/generate_changelog.py)
- Polls all public repositories in `AOSPA-ON-CMF-PHONE-1` every 30 minutes (off-peak `:17` / `:47` UTC), updates `CHANGELOG.md`, `README.md`, `changelogs/latest.md`, and dated snapshots in this repository, and keeps the **Latest Changes** table on the [`AOSPA-ON-CMF-PHONE-1`](https://github.com/AOSPA-ON-CMF-PHONE-1) home page synced automatically via `github-actions[bot]`.
- Zero PATs or manual secrets required (uses GitHub's native short-lived `GITHUB_TOKEN`).

## Copyright

```
Copyright (C) 2026 Paranoid Android

SPDX-License-Identifier: Apache-2.0
```
