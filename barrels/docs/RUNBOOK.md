# RUNBOOK.md — robot setup / ops

**Updated:** 2026-11-30. Tanush's robot: **AIM-4A8B6118**.

**Now (2026-12-02).** Two ways to see our boxes live: the `b` key in Dave's normal camera viewer (2026-11-29, checked on the robot 2026-12-02), or our own programs `BarrelTracker` / `BarrelViewer` in `barrels/live/`. Both run `pipeline.detect_frame` (color step, detector, stripe by contrast), about 81 ms a frame on the laptop (EXPERIMENTS 2026-11-30, after the speed-up). The live rate on the robot is not measured yet: `camview.measure_rate(robot)`, below.

```zsh
cd ~/Desktop/Celeste && source setup.zsh        # venv, aim_fsm, simple_cli, ROBOT=192.168.4.1 (AP mode)
# export ROBOT=<ip>                             # only if the robot is on a wifi network instead
ping -c 3 $ROBOT
cd vex-aim-tools/barrels/live && simple_cli BarrelTracker     # or BarrelViewer; or plain simple_cli from vex-aim-tools/ for the b key
```

Quit with **Ctrl+\** before powering the robot off. Save a frame of anything that looks wrong and say which file.

## Our boxes in Dave's camera viewer (the `b` key, 2026-11-29)

Start plain `simple_cli` (from `vex-aim-tools/`, any program), open the camera viewer if it is not up (`show viewer`), click the viewer window and press **`b`**. Our boxes are drawn on the viewer's annotated picture (yellow = orange barrel, green = blue, 2 px; our own live windows keep 1 px) and a banner says `Barrel boxes ON, vendor boxes hidden`: while ours are on, the vendor's object boxes are not drawn (AprilTag outlines and the crosshair stay). `b` again turns ours off, stops our detector and brings the vendor's boxes back. Checked on the robot 2026-12-02 (on/off, 2 px visible, lag fine, `S` snapshot); hiding the vendor's boxes added the same day, not yet seen live. The console prints a line when the number of barrels changes. `S` saves the annotated picture with our boxes in it; `m` hides all annotation. Since 2026-12-02 the boxes are steadied as in `BarrelTracker`: a barrel shows after 3 of the last 4 detector runs agree, stays through one missed run, and its box is the median of the last 3 (Tanush saw boxes flicker live). So a new barrel appears about 3 runs late (about 0.3 s) and a one-run false box never shows. The boxes lag the picture by one detector run (about 0.1 to 0.25 s on the laptop).

**Live frame rate** (Dave's question, 2026-11-30): at `C>` type `from barrels import camview; camview.measure_rate(robot)`. For 20 s it runs the detector on every frame it can take and prints the stream's frames a second, the detector's answers a second, the share skipped and the lag from a frame's arrival to its boxes. On the laptop with a simulated 15 fps stream: 7.8 answers a second, lag 145 ms median.

Code: a small upstream change (the `b` key in `qml/ui/CamKeymap.qml` and `qml/CamView.qml`, `toggleBarrels` in `viewer/cam_viewer.py`, an extra overlay slot in `viewer/camera_provider.py` that also hides the vendor's object boxes while it is set, a `hide_aiobj` switch in `viewer/camera_overlay.py`, the help line); our side is `src/barrels/camview.py` (`BarrelOverlay`, `measure_rate`).

---

## Standard startup

```zsh
cd ~/Desktop/Celeste
source setup.zsh                 # venv + PYTHONPATH (aim_fsm, the websocket library) + genfsm/simple_cli on PATH + ROBOT=192.168.4.1
export ROBOT=<ip>                # AFTER sourcing, if not in AP mode
ping -c 3 $ROBOT
cd vex-aim-tools
simple_cli                       # or: simple_cli Celeste / simple_cli Lab6a
```

`setup.zsh` lives outside the repo (it holds credentials); never commit it.

## The live barrel feed (`barrels/live/`)

Two programs, same detector, same commands; pick one:

```zsh
cd ~/Desktop/Celeste/vex-aim-tools/barrels/live
simple_cli BarrelViewer          # the per-frame answer, once a second: what tools/detect_image.py would say about each frame
simple_cli BarrelTracker         # boxes that persist: a barrel is shown after 3 of the last 4 frames agree (5 frames a second)
genfsm BarrelViewer.fsm          # only after editing a .fsm — rewrites the .py next to it (both .py files are committed)
```

**Swapping the front end** (2026-11-09): the default is the hs model (`results/2026-11-09_hs_candidate/config.json`, adopted 2026-11-09). Set `BARRELS_MODEL` to another results `config.json` that carries a fitted model and both programs and `tools/detect_image.py` use that instead; e.g. the old v1 front end for a side-by-side: `export BARRELS_MODEL=~/Desktop/Celeste/vex-aim-tools/barrels/results/2026-10-20_v1_test_adaptive/config.json` before `simple_cli`; `unset BARRELS_MODEL` to go back. The program prints which model it loaded when it is not the default.

At the `C>` prompt (both programs):

| command | does |
|---|---|
| `tm boxes` / `tm seg` / `tm both` | the boxes (default; yellow = orange barrel, green = blue, 1 px) / the segmentation: the main window dims every pixel not classified orange or blue (barrel-colored pixels stay at full brightness) and a second window, `barrels seg` or `barrels (tracked) seg`, shows only the classified pixels in their class color on black / the seg pair with the boxes on the main window. `tm boxes` closes the second window (within one refresh) |
| `tm save` | writes the current raw frame as `snapshots/robot_snapN.png` under `barrels/live/` (the camera viewer's naming; N continues past existing files, never overwrites), and next to it `robot_snapN_vendor.json` (the vendor detector's object list for that frame) and `robot_snapN_vendor.png` (a copy of the frame with the vendor's boxes drawn; the raw frame is never drawn on). The console line ends with `vendor: 2 objects (OrangeBarrel, BlueBarrel)` or `vendor NOT available (reason)`; the frame is saved either way |
| `tm rec` | writes every frame for ten seconds (at most ten a second) into `snapshots/rec_<stamp>/frame_NNN.png` + `frames.json` (time, frame count and the vendor detector's answer per file) |
| `tm raw` | BarrelTracker only: also draw this frame's own boxes in white, to compare with the persisting ones |

- The console prints one line when the number of barrels shown changes, one when a frame is saved, one when a recording finishes.
- `snapshots/` is gitignored. **Import the keepers right away:** `python barrels/tools/import_snaps.py --src barrels/live/snapshots --light … --surface … --scenes …` (`DATA.md`); delete a bad `robot_snapN.png` before importing. Do not mix `tm save` with the camera viewer's `s` key in one session: the viewer's counter restarts at 0 and would overwrite. Recordings are for replaying the multi-frame view offline; keep the folder until that is done.
- Both programs run `pipeline.detect_frame` exactly as `tools/detect_image.py` does (same model, detector, stripe by contrast, camera preset); about 105 ms per frame on the laptop (86 median; EXPERIMENTS 2026-11-30). The 3-of-4 rule is `src/barrels/tracker.py` (`TrackConfig`); saving is `src/barrels/capture.py`.
- `simple_cli` must be started **from `barrels/live/`**: it imports the program and `barrel_live.py` (what the two share) from the current directory. From elsewhere: `simple_cli`, then `cd` there and `runfsm('BarrelViewer')`.
- Quit with **Ctrl+\** before powering the robot off (below). If the window stops updating, `restart img_thread` at the prompt restarts the camera stream.
- Edit → test cycle: change the `.fsm`, run `genfsm` again, then `runfsm('BarrelViewer')` at the prompt (reloads that module; a change to `barrel_live.py` needs `simple_cli` restarted). If `simple_cli` warns that the `.py` is older than the `.fsm`, you forgot `genfsm`.

## The vendor detector's answer with every frame (2026-11-18; checked on the robot 2026-11-19)

The robot's built-in detector ("aivision") runs on the robot all the time and its object list arrives in every status packet (about 20 a second): `robot.robot0.status['aivision']['objects']` = `{count, items}`; each item has `type_str` (`aiobj` for a model object, `tag` for an AprilTag), `id` (0 SportsBall, 1 BlueBarrel, 2 OrangeBarrel, 3 Robot), `name`, `originx`, `originy`, `width`, `height` (top-left corner and size, in **320×240** units: multiply by 2 for our 640×480 frame) and `score`. Nothing has to be requested or switched on, so reading it does not slow the image stream (tag detection, the slow one, stays off).

`tm save` pairs each camera frame with the list that was current when the frame arrived and writes the three files of the table above. `barrels/tools/import_snaps.py` then moves the `.json` to `barrels/data/vendor/<stem>_vendor.json` under the frame's new name (the dry run shows it; the `_vendor.png` look-at copies stay in `snapshots/`, delete them when done). Schema: `DATA.md`, "Vendor detections". Once the frames are imported, assigned to a split and boxed: `python barrels/tools/report.py --vendor` scores the vendor next to our detector on those frames (`HOW-IT-WORKS.md` §4).

**Live check of the vendor save, 2026-11-19 (black ottoman lid): it works.** `tm save` with two barrels prints `vendor: 2 objects (OrangeBarrel, BlueBarrel)`; the `.json` says `"available": true`, `"read_at": "frame"`; the boxes in `_vendor.png` sit tight on the right barrels; `score` runs 0 to 100 (98 and 99 seen); an empty frame gives `0 objects`; the importer carried all 36 vendor files of the first shoot. Not yet checked: whether the box trails a moving barrel, and whether the stream slows (the 2026-11-16 recordings have 49 and 51 files in ten seconds with `tm rec`). Seen in passing: `tm save` starts again at `robot_snap0` when the top level of `snapshots/` holds no `robot_snapN.png`, so move a finished session's files into a subfolder and never mix two sessions there; auto exposure darkens the frame when a hand comes in, so wait about three seconds after the hand is out.

## Networking

- **Home wifi:** the robot joins home wifi; the IP is **NOT reserved**, so check the robot's Settings → Radio → Station each time (was 10.0.0.90). Optional fix: reserve it in the Xfinity router (10.0.0.1 → Connected Devices → Add Device with Reserved IP; Station MAC starts `F4:12:FA`).
- **Campus:** `export ROBOT=AIM-4A8B6118.wifi.local.cmu.edu` (worked 9/30, before the home-wifi setup; recheck).
- **AP mode:** robot Settings → Radio → Access Point; join the `AIM-xxxxxxxx` wifi (password `AIM12345`); `ROBOT=192.168.4.1`; no internet while connected.

## Using simple_cli

- Commands go at the `C>` prompt in Terminal: `tm <text>` sends a text message to the running state machine, `show objects`, `show pose`, `show viewer` (camera), `show active` (which nodes run), `runfsm('Name')` (start / reload a program).
- Viewers: camera, world, particle, path (`h` for keys). Camera viewer `s` saves `snapshots/robot_snapN.png`, `S` (shift) saves `snapshots/robot_asnapN.png`, the picture with the vendor's boxes and the crosshairs drawn on it (a picture only, no numbers; both keys share one counter) — **the counter resets each session, import immediately** per `DATA.md`.
- **Quit with Ctrl+\ before powering off the robot** — otherwise an endless `ws_status reconnecting` loop + a cv2 crash.

## Noise / known harmless errors

- `ev_poll_posix.cc ... FD from fork parent` gRPC spam is harmless (try `GRPC_VERBOSITY=ERROR`).
- Occasional `ws_status reconnecting` = wifi flakiness.

## FSM programs (aim_fsm)

- `genfsm X.fsm` → `X.py` beside it; `simple_cli X` (from that folder) or `runfsm('X')` at the prompt. The file must define a class named like the module, subclassing `StateMachineProgram`.
- Nodes = actions (`StateNode.start`), transitions = event reactions: `=N=>` immediately, `=C=>` on completion, `=T(secs)=>` timer, `=TM=>` / `=TM('text')=>` on a `tm` message (regex, anchored at the start), `=S=>` / `=F=>` success / failure, `=D=>` data. Nested node classes are referenced as `self.Name()` in `$setup{}` and get `.parent` = the program.
- `robot.camera_image` is the latest 640×480 **RGB** frame; `imshow(name, array)` (from `aim_fsm`) shows an RGB array in a PyQt window and is safe to call from the robot thread; `cv2.imshow` from there is not.
