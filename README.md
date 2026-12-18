# MineOS / MineScript Toolkit

> **A hobby project that grew into a modular Minecraft automation and control ecosystem.**

MineOS is Diyan Amin’s evolving collection of Python scripts for Minecraft through MineScript. It began with practical in-game tooling, then grew to include scanning, job orchestration, networking, GUI experiments, Arduino peripherals and webcam-based gesture control. This repository is a **project in progress**, not a standalone operating system. Most of the development of this project was done in 2026 and was started in 2025.

## Highlights

- **Ore scanning:** inspect ores and group finds into veins.
- **Automation and orchestration:** a shared framework with job and data helpers.
- **Event monitoring:** watch block changes, including events from cobblestone generators.
- **Networking:** local socket messages connect monitoring scripts and receiver logic.
- **Hardware:** Arduino serial controls, buttons and an RGB LED representing the selected ore.
- **Computer vision:** a MediaPipe/OpenCV hand-gesture detector developed for Python 3.13.
- **Interfaces:** GUI experiments, and an OLED dashboard concept (hardware integration is not yet confirmed).

## Script catalogue (54-file inventory)

| # | Python file | Summary / verification status |
|---:|---|---|
| 1 | `msf.py` | Core framework utilities and shared MineScript helpers. |
| 2 | `m.py` | Local convenience module used by MineOS scripts; import behaviour and exposed functions should be documented. |
| 3 | `job.py` | Job/process-management utilities for coordinating longer-running scripts. |
| 4 | `data.py` | Data and persistence helpers; previously discussed for configuration/storage. |
| 5 | `scan.py` | Ore scanning and vein-detection logic. |
| 6 | `arduino.py` | Serial integration between Arduino buttons/status hardware and Python. |
| 7 | `hacks.py` | GUI-oriented tools and analytics/dashboard experiments. |
| 8 | `track.py` | Tracking utilities; exact commands and arguments need source verification. |
| 9 | `watch.py` | Block-state monitoring, including repeated cobblestone-generator break events. |
| 10 | `sendmsg.py` | Socket message sender used by the monitoring/network layer. |
| 11 | `counter.py` | Socket receiver/event-handler experiments, including cobblestone-generator events. |
| 12 | `gesture_detector.py` | OpenCV + MediaPipe hand landmark detection and gesture classification; Python 3.13 Tasks API migration. |
| 13 | `send.py` | Simple RAM-like module. Sends a message in local chat. |
| 15 | `death.py` | Wreak death on whomever you want! |
| 16 | `listen.py` | Task handler for things like orbital strikes, mob strikes (idea from **Spokeishere**), etc! |

And many more!

### MineScript runtime dependencies (not counted in the 54 user scripts)

- `minescript.py`: generated, user-facing MineScript API module.
- `minescript_runtime.py`: generated low-level communication runtime. It starts service/watchdog threads and communicates with the mod over standard input/output.
- **Do not edit generated MineScript system files in place**; updates may overwrite them.

## How the pieces fit together

1. Minecraft and MineScript provide the in-game execution environment.
2. Shared helpers (`msf.py`, `m.py`, `job.py`, `data.py`) support script organisation.
3. `scan.py`, `track.py` and monitoring tools perform domain-specific tasks.
4. `sendmsg.py` and `counter.py` explore socket-based event exchange.
5. `arduino.py` connects serial hardware; `gesture_detector.py` adds hand gestures as another input source.

## Environment and setup notes

- Python 3.13 has been used for the MineScript scripts in this project.
- Gesture detection uses OpenCV and MediaPipe’s **Tasks** API with a locally downloaded `hand_landmarker.task` model.
- Some MineScript launches use a restricted environment; validate home and cache paths before importing libraries that need them.
- Serial hardware needs an available COM port; close competing serial monitors before connecting.
- The OLED display experiment requires reliable electrical connections; temporary unsoldered contact was not reliable.

> Install dependencies according to the imports actually present in each script. This README deliberately does not claim one universal install command or tested version pins.

## Development status

- **Working in standalone Python:** live hand-gesture detection and webcam preview.
- **Demonstrated in MineScript:** the hand-control integration has been reported operational.
- **Hardware:** Arduino RGB-selected-ore indicator; OLED connection/installation still evolving.
- **Under development:** cohesive documentation, module boundaries, remote control and more robust error handling.

## Debugging lessons

- Before assuming a hang, write explicit checkpoints around imports and expensive initialisation.
- Verify that `mediapipe as mp` is imported before accessing `mp.tasks`.
- Use raw string literals or forward slashes for Windows absolute paths.
- Separate actual errors from the logging of TensorFlow, MediaPipe and LiteRT.
- Release movement keys when a gesture disappears or a controller shuts down.

## Credits

- **Diyan Amin:** MineOS project and its integrations.
- **maxuser0 / maxuser:** Minescript , the Minecraft scripting platform that MineOS builds upon. (https://modrinth.com/user/maxuser or https://www.curseforge.com/members/maxuser0/projects)

## Project disclaimer

These tools were created for experimentation, learning and personal Minecraft projects. Test each script in a safe world and comply with the rules of any server you play on.

## License

MIT, free to use and contribute (fork).

---