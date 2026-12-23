<p align="center">
  <a href="https://github.com/slickrick773/lookout"><img src="https://raw.githubusercontent.com/slickrick773/lookout/main/media/lookout-boot.png" height="250" alt="Lookout's boot screen"></a>
  <a href="https://github.com/slickrick773/skinwalker"><img src="https://raw.githubusercontent.com/slickrick773/skinwalker/main/media/skinwalker-boot.png" height="250" alt="Skinwalker's boot screen"></a>
</p>

<h3 align="center">slickrick773 🏴‍☠️</h3>

<p align="center"><b>Security researcher: embedded, wireless, RF.</b><br>
I bring firmware up on new boards, dig out what the datasheets leave out,<br>and prove every claim on real hardware.</p>

<p align="center">
  <a href="https://discord.com/users/257432464815947776"><img src="https://img.shields.io/badge/Discord-slickrick773-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord"></a>
  <a href="https://www.instagram.com/slickrick773_/"><img src="https://img.shields.io/badge/Instagram-slickrick773__-E4405F?style=for-the-badge&logo=instagram&logoColor=white" alt="Instagram"></a>
  <a href="https://www.youtube.com/@SlickyRicky773"><img src="https://img.shields.io/badge/YouTube-SlickyRicky773-FF0000?style=for-the-badge&logo=youtube&logoColor=white" alt="YouTube"></a>
</p>

## Try it

Plug a board into desktop Chrome or Edge. Nothing to install.

<p>
  <a href="https://slickrick773.github.io/lookout/"><img src="https://img.shields.io/badge/FLASH-LOOKOUT-39FF14?style=for-the-badge&labelColor=111111" alt="Flash Lookout"></a>
  <a href="https://slickrick773.github.io/skinwalker/"><img src="https://img.shields.io/badge/FLASH-SKINWALKER-FF3B30?style=for-the-badge&labelColor=111111" alt="Flash Skinwalker"></a>
  <a href="https://slickrick773.github.io/ESP32-C5-BSP/"><img src="https://img.shields.io/badge/RUN-BOARD%20DOCTOR-00B2FF?style=for-the-badge&labelColor=111111" alt="Run the board doctor"></a>
  <a href="https://github.com/slickrick773/waveshare-c5-35-battery-case"><img src="https://img.shields.io/badge/PRINT-THE%20CASE-FFB000?style=for-the-badge&labelColor=111111" alt="Print the case"></a>
</p>

## What I make

<table>
<tr>
<td width="50%" valign="top">

### [Lookout](https://github.com/slickrick773/lookout)
[![release](https://img.shields.io/github/v/release/slickrick773/lookout?style=flat-square&color=39FF14&labelColor=111111)](https://github.com/slickrick773/lookout/releases/latest)

A handheld that watches for cameras, trackers and drones on Wi-Fi and Bluetooth.

</td>
<td width="50%" valign="top">

### [Skinwalker](https://github.com/slickrick773/skinwalker)
[![release](https://img.shields.io/github/v/release/slickrick773/skinwalker?style=flat-square&color=FF3B30&labelColor=111111)](https://github.com/slickrick773/skinwalker/releases/latest)

A handheld that plays the signals a detector should catch, to test one.

</td>
</tr>
<tr>
<td valign="top">

### [ESP32-C5-BSP](https://github.com/slickrick773/ESP32-C5-BSP)
[![release](https://img.shields.io/github/v/release/slickrick773/ESP32-C5-BSP?style=flat-square&color=00B2FF&labelColor=111111)](https://github.com/slickrick773/ESP32-C5-BSP/releases/latest)

Board support for the Waveshare ESP32-C5 3.5-inch and 2.8-inch touch boards. Every capability is tagged by how it was proven; the [hardware findings](https://github.com/slickrick773/ESP32-C5-BSP/blob/main/docs/HARDWARE-FINDINGS.md) include what did not work.

</td>
<td valign="top">

### [Battery case](https://github.com/slickrick773/waveshare-c5-35-battery-case)

A deeper 3D-printed back for the 3.5-inch board, with room for a 3000 mAh battery, a speaker and two antenna jacks. One piece, no supports, no glue.

</td>
</tr>
</table>

<!-- FIRMWARES:START -->
## One board, fourteen firmwares

I brought the Waveshare ESP32-C5-Touch-LCD-3.5 up on each of these and carry the fixes upstream. **Eleven have my work merged; three are in review.**

<details>
<summary><b>The full list, with every pull request</b></summary>

<br>

| Firmware | Landed | In review |
|---|---|---|
| [Marauder](https://github.com/justcallmekoko/ESP32Marauder) | board support, in `develop`; clean boot [#1691](https://github.com/justcallmekoko/ESP32Marauder/pull/1691) | wardrive BLE bridge [#1671](https://github.com/justcallmekoko/ESP32Marauder/pull/1671), USB serial [#1669](https://github.com/justcallmekoko/ESP32Marauder/pull/1669), CLI scan messages [#1661](https://github.com/justcallmekoko/ESP32Marauder/pull/1661) |
| [Bruce](https://github.com/BruceDevices/firmware) | board port [#2995](https://github.com/BruceDevices/firmware/pull/2995), audio fix [#2994](https://github.com/BruceDevices/firmware/pull/2994), clean boot [#3067](https://github.com/BruceDevices/firmware/pull/3067), header docs [#2998](https://github.com/BruceDevices/firmware/pull/2998) |  |
| [Launcher](https://github.com/bmorcelli/Launcher) | board port [#458](https://github.com/bmorcelli/Launcher/pull/458) |  |
| [GhostESP](https://github.com/GhostESP-Revival/GhostESP) | board support [#433](https://github.com/GhostESP-Revival/GhostESP/pull/433) |  |
| [Picoware](https://github.com/jblanked/Picoware) | board port [#361](https://github.com/jblanked/Picoware/pull/361), audio [#373](https://github.com/jblanked/Picoware/pull/373), Wi-Fi and timer fixes [#372](https://github.com/jblanked/Picoware/pull/372) [#374](https://github.com/jblanked/Picoware/pull/374) [#360](https://github.com/jblanked/Picoware/pull/360) |  |
| [PorkChop](https://github.com/Xombi3/Porkchop-cyd-Port) | board port [#11](https://github.com/Xombi3/Porkchop-cyd-Port/pull/11), WarDriveGo bridge [#14](https://github.com/Xombi3/Porkchop-cyd-Port/pull/14) |  |
| [SquachWatch](https://github.com/skizzophrenic/SquachWatch-CYD) | board support [#83](https://github.com/skizzophrenic/SquachWatch-CYD/pull/83), touch without calibration and GPS over I²C [#161](https://github.com/skizzophrenic/SquachWatch-CYD/pull/161) |  |
| [WardriveESP](https://github.com/RocketGod-git/wardriveesp-community) | board port [#2](https://github.com/RocketGod-git/wardriveesp-community/pull/2) |  |
| [umbravox](https://github.com/Em3ritus/umbravox) | board support [#1](https://github.com/Em3ritus/umbravox/pull/1), handheld UI and browser installer [#2](https://github.com/Em3ritus/umbravox/pull/2) |  |
| [rune](https://github.com/Baph0Mau5/rune) | battery gauge and GPS over I²C [#2](https://github.com/Baph0Mau5/rune/pull/2), GPS line fix [#3](https://github.com/Baph0Mau5/rune/pull/3), bonded BLE link [#4](https://github.com/Baph0Mau5/rune/pull/4) |  |
| [SGT WARHOG](https://github.com/0ct0sec/SGTWARHOG) | 3.5-inch board [#1](https://github.com/0ct0sec/SGTWARHOG/pull/1) |  |
| [AWOKxDAG](https://github.com/dagnazty/awokxdag) |  | board profile [#11](https://github.com/dagnazty/awokxdag/pull/11) |
| [Piglet](https://github.com/Hamspiced/piglet) |  | board port and mesh node [#20](https://github.com/Hamspiced/piglet/pull/20) |
| [ChimeraBLE](https://github.com/MatthewKuKanich/ChimeraBLE) |  | board target with touch UI [#2](https://github.com/MatthewKuKanich/ChimeraBLE/pull/2) |

</details>
<!-- FIRMWARES:END -->

[All pull requests](https://github.com/pulls?q=is%3Apr+author%3Aslickrick773)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/slickrick773/slickrick773/output/snake-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/slickrick773/slickrick773/output/snake.svg">
    <img src="https://raw.githubusercontent.com/slickrick773/slickrick773/output/snake-dark.svg" alt="A snake eating my contribution graph">
  </picture>
</p>
