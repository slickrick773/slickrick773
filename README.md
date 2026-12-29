<p align="center">
<picture>
  <source media="(max-width: 600px)" srcset="assets/hero-phone.svg">
  <img src="assets/hero.svg" width="100%" alt="slickrick773">
</picture>
</p>

<p align="center"><b>Security researcher: embedded, wireless, RF.</b><br>
I bring firmware up on new boards, dig out what the datasheets leave out,<br>and prove every claim on real hardware. 🏴‍☠️</p>

<p align="center">
<a href="https://discord.com/users/257432464815947776"><img src="assets/soc-discord.svg" width="120" alt="Discord"></a>
<a href="https://www.instagram.com/slickrick773_/"><img src="assets/soc-instagram.svg" width="120" alt="Instagram"></a>
<a href="https://www.youtube.com/@SlickyRicky773"><img src="assets/soc-youtube.svg" width="120" alt="Youtube"></a>
</p>

## What I make

Plug a board into desktop Chrome or Edge to flash it. Nothing to install.

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/slickrick773/lookout"><img src="assets/lookout.svg" width="100%" alt="Lookout"></a>
<p>A handheld that watches for cameras, trackers and drones on Wi-Fi and Bluetooth.</p>
<a href="https://slickrick773.github.io/lookout/"><img src="assets/btn-lookout.svg" width="200" align="middle" alt="Flash Lookout"></a> <a href="https://github.com/slickrick773/lookout/releases/latest"><img src="https://img.shields.io/github/v/release/slickrick773/lookout?style=flat-square&color=485860&labelColor=101018" align="middle" alt="release"></a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/slickrick773/skinwalker"><img src="assets/skinwalker.svg" width="100%" alt="Skinwalker"></a>
<p>A handheld that plays the signals a detector should catch, to test one.</p>
<a href="https://slickrick773.github.io/skinwalker/"><img src="assets/btn-skinwalker.svg" width="200" align="middle" alt="Flash Skinwalker"></a> <a href="https://github.com/slickrick773/skinwalker/releases/latest"><img src="https://img.shields.io/github/v/release/slickrick773/skinwalker?style=flat-square&color=485860&labelColor=101018" align="middle" alt="release"></a>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/slickrick773/ESP32-C5-BSP"><img src="assets/bsp.svg" width="100%" alt="ESP32-C5-BSP"></a>
<p>Board support for the Waveshare ESP32-C5 3.5-inch and 2.8-inch touch boards. Every capability is tagged by how it was proven; the <a href="https://github.com/slickrick773/ESP32-C5-BSP/blob/main/docs/HARDWARE-FINDINGS.md">hardware findings</a> include what did not work.</p>
<a href="https://slickrick773.github.io/ESP32-C5-BSP/"><img src="assets/btn-bsp.svg" width="200" align="middle" alt="Run ESP32-C5-BSP"></a> <a href="https://github.com/slickrick773/ESP32-C5-BSP/releases/latest"><img src="https://img.shields.io/github/v/release/slickrick773/ESP32-C5-BSP?style=flat-square&color=485860&labelColor=101018" align="middle" alt="release"></a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/slickrick773/waveshare-c5-35-battery-case"><img src="assets/case.svg" width="100%" alt="Battery case"></a>
<p>A deeper 3D-printed back for the 3.5-inch board, with room for a 3000 mAh battery, a speaker and two antenna jacks. One piece, no supports, no glue.</p>
<a href="https://github.com/slickrick773/waveshare-c5-35-battery-case"><img src="assets/btn-case.svg" width="200" align="middle" alt="Print Battery case"></a>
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
    <img src="https://raw.githubusercontent.com/slickrick773/slickrick773/output/snake.svg" alt="A snake eating my contribution graph">
  </picture>
</p>
