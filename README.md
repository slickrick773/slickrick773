### slickrick773 🏴‍☠️

**Security researcher — embedded, wireless, RF.**

I bring firmware up on new boards, dig out what the datasheets leave out,
and prove every claim on real hardware.

`Wi-Fi` · `BLE` · `sub-GHz` · `RF` · `GPS` · `hardware RE`

[Discord](https://discord.com/users/257432464815947776) · [Instagram](https://www.instagram.com/slickrick773_/) · [YouTube](https://www.youtube.com/@SlickyRicky773)

### ESP32-C5-BSP

**[ESP32-C5-BSP](https://github.com/slickrick773/ESP32-C5-BSP)** is board support for the Waveshare ESP32-C5 3.5-inch and 2.8-inch touch boards: display, touch, GPS, speaker and microphone, clock, IMU, battery and microSD. Every capability is tagged by how it was proven, and the [hardware findings](https://github.com/slickrick773/ESP32-C5-BSP/blob/main/docs/HARDWARE-FINDINGS.md) record what the bench showed, including the things that did not work.

Install from the PlatformIO registry as `slickrick773/ESP32-C5-BSP`.

### My own firmware

- **[Lookout](https://github.com/slickrick773/lookout)**: a handheld that watches for cameras, trackers and drones on Wi-Fi and Bluetooth. v0.1.0, with a [browser flasher](https://slickrick773.github.io/lookout/).
- **[Skinwalker](https://github.com/slickrick773/skinwalker)**: a handheld that plays the signals a detector should catch, to test one. v0.1.0, with a [browser flasher](https://slickrick773.github.io/skinwalker/).

### One board, fourteen firmwares

I brought the Waveshare ESP32-C5-Touch-LCD-3.5 up on each of these and carry the fixes upstream.

| Firmware | Landed | In review |
|---|---|---|
| [Marauder](https://github.com/justcallmekoko/ESP32Marauder) | board support, in `develop`; clean boot [#1691](https://github.com/justcallmekoko/ESP32Marauder/pull/1691) | wardrive BLE bridge [#1671](https://github.com/justcallmekoko/ESP32Marauder/pull/1671), USB serial [#1669](https://github.com/justcallmekoko/ESP32Marauder/pull/1669), CLI scan messages [#1661](https://github.com/justcallmekoko/ESP32Marauder/pull/1661) |
| [Bruce](https://github.com/BruceDevices/firmware) | board port [#2995](https://github.com/BruceDevices/firmware/pull/2995), audio fix [#2994](https://github.com/BruceDevices/firmware/pull/2994), clean boot [#3067](https://github.com/BruceDevices/firmware/pull/3067), header docs [#2998](https://github.com/BruceDevices/firmware/pull/2998) | |
| [Launcher](https://github.com/bmorcelli/Launcher) | board port [#458](https://github.com/bmorcelli/Launcher/pull/458) | |
| [GhostESP](https://github.com/GhostESP-Revival/GhostESP) | board support [#433](https://github.com/GhostESP-Revival/GhostESP/pull/433) | |
| [Picoware](https://github.com/jblanked/Picoware) | board port [#361](https://github.com/jblanked/Picoware/pull/361), audio [#373](https://github.com/jblanked/Picoware/pull/373), Wi-Fi and timer fixes [#372](https://github.com/jblanked/Picoware/pull/372) [#374](https://github.com/jblanked/Picoware/pull/374) [#360](https://github.com/jblanked/Picoware/pull/360) | |
| [PorkChop](https://github.com/Xombi3/Porkchop-cyd-Port) | board port [#11](https://github.com/Xombi3/Porkchop-cyd-Port/pull/11), WarDriveGo bridge [#14](https://github.com/Xombi3/Porkchop-cyd-Port/pull/14) | |
| [SquachWatch](https://github.com/skizzophrenic/SquachWatch-CYD) | board support [#83](https://github.com/skizzophrenic/SquachWatch-CYD/pull/83), touch without calibration and GPS over I²C [#161](https://github.com/skizzophrenic/SquachWatch-CYD/pull/161) | |
| [WardriveESP](https://github.com/RocketGod-git/wardriveesp-community) | board port [#2](https://github.com/RocketGod-git/wardriveesp-community/pull/2) | |
| [umbravox](https://github.com/Em3ritus/umbravox) | board support [#1](https://github.com/Em3ritus/umbravox/pull/1), handheld UI and browser installer [#2](https://github.com/Em3ritus/umbravox/pull/2) | |
| [rune](https://github.com/Baph0Mau5/rune) | battery gauge and GPS over I²C [#2](https://github.com/Baph0Mau5/rune/pull/2), GPS line fix [#3](https://github.com/Baph0Mau5/rune/pull/3), bonded BLE link [#4](https://github.com/Baph0Mau5/rune/pull/4) | |
| [AWOKxDAG](https://github.com/dagnazty/awokxdag) | | board profile [#11](https://github.com/dagnazty/awokxdag/pull/11) |
| [Piglet](https://github.com/Hamspiced/piglet) | | board port and mesh node [#20](https://github.com/Hamspiced/piglet/pull/20) |
| [ChimeraBLE](https://github.com/MatthewKuKanich/ChimeraBLE) | | board target with touch UI [#2](https://github.com/MatthewKuKanich/ChimeraBLE/pull/2) |
| [SGT WARHOG](https://github.com/0ct0sec/SGTWARHOG) | | 3.5-inch board [#1](https://github.com/0ct0sec/SGTWARHOG/pull/1) |

[All pull requests](https://github.com/pulls?q=is%3Apr+author%3Aslickrick773)
