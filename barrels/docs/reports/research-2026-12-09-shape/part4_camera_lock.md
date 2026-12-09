# Part 4: Can the VEX AIM camera's exposure and white balance be locked? What did RoboCup teams gain from fixing them?

> Part of `../RESEARCH-2026-12-09-shape.md`. Written by a research subagent on 2026-12-09; kept as written. Its suggestions were made without knowledge of the experiment log, so some of what it calls new may already be tried here; the summary page sorts that out. One correction: it cites `RUNBOOK.md:74` for a settle time of "about three seconds". That sentence is not in the project's docs; the settle time is unmeasured.

Research date: 2026-12-09. Nothing was run on a robot. No socket was opened to one.

## Direct answer

1. **No.** Nothing public locks or sets exposure, gain or white balance on the AIM: not `aim_fsm`, not the vendor `vex` websocket library (42 named commands, none for the camera), not the AIM API pages, not the VEXcode AIM color utility.
2. No undocumented path is proven. Two leads are worth a question to VEX: the firmware answers `cmd_unknown` to names it does not know, and VEX's sister product, the V5 AI Vision Sensor, runs auto white balance once at power-on and has a "start AWB" call.
3. RoboCup teams that fixed their cameras kept their color tables valid and cut blur, and paid with calibration at every venue. When the league moved to window light, the strong teams went back to auto exposure and made the decision relative. That second half carries over here.

## Part A: this robot

### A1. What the code on this machine shows

The vendor library is not in the venv. It is a checkout at `/Users/tanush/Desktop/Celeste/AIM_Websocket_Library` (remote `touretzkyds/AIM_Websocket_Library`, version 1.0.1 per `CHANGELOG.md`), put on `PYTHONPATH` by `setup.zsh` (`barrels/docs/RUNBOOK.md:30`). `aim_fsm` imports it as `vex` (`aim_fsm/robot.py:7`).

How a frame arrives:

- Four websockets: `ws://<host>/ws_status`, `ws_img`, `ws_cmd`, `ws_audio` (`AIM_Websocket_Library/vex/aim.py:85-89, 143, 428, 481, 501`).
- The image stream has one control: a single binary byte, `1` to start, `0` to stop (`vex/aim.py:468-476`). No resolution, quality or exposure parameter. Each message is one JPEG (`vex/aim.py:450`).
- `aim_fsm` starts the stream with `robot0.vision.get_camera_image()` and turns tag detection off (`aim_fsm/robot.py:66-68`), then decodes each JPEG (`aim_fsm/robot.py:147-152`). `aim_fsm/camera.py:1-24` holds only geometry.
- Commands are JSON, `{"cmd_id": "<name>", ...}`, on `ws_cmd` (`vex/vex_messages.py:10-17`, `vex/aim.py:680-692`). The robot answers `cmd_unknown` to a name it does not know (`vex/aim.py:708-710`).

Everything camera- or vision-related that the library exposes (the other 34 named commands are program start, drive, turn, pose, screen, emoji, sound and IMU; the kicker adds its kick types):

| Library call | `cmd_id` | What it does | Source |
|---|---|---|---|
| `vision.get_camera_image()` | none (byte on `ws_img`) | newest JPEG | `vex/aim.py:2116-2133` |
| `vision.tag_detection(bool)` | `tag_detection` | AprilTags on/off | `vex/aim.py:2054`, `vex_messages.py:620` |
| `vision.color_detection(bool, merge)` | `color_detection` | vendor color blobs on/off | `vex/aim.py:2066`, `vex_messages.py:632` |
| `vision.model_detection(bool)` | `model_detection` | vendor neural model on/off | `vex/aim.py:2079`, `vex_messages.py:645` |
| `vision.color_description(Colordesc)` | `color_description` | vendor color signature: RGB, hue range, saturation range | `vex/aim.py:2091`, `vex_messages.py:571` |
| `vision.code_description(Codedesc)` | `code_description` | vendor color code | `vex/aim.py:2103`, `vex_messages.py:593` |
| `vision.get_data(...)` | none | reads `status["aivision"]` | `vex/aim.py:1887` |
| `screen.show_aivision()`, `hide_aivision()` | `show_aivision`, `hide_aivision` | vendor view on the robot's screen | `vex/aim.py:1476-1484` |
| `led.on(led, color)`, `led.off(led)` | `light_set` | six RGB LEDs at 45, 100, 155, 210, 265, 315 degrees | `vex/aim.py:1667-1728`, `vex_globals.py:62-75` |

A search of `vex/`, `examples/` and `utils/` for exposure, white balance, awb, brightness and gain finds no camera hit. The status template has `aivision.classnames` and `aivision.objects` only, no exposure or gain read-back (`vex/aim.py:144-187`). VEX's own repository (`VEX-Robotics/AIM_Websocket_Library`, `main`, compared today) has the same 42 names. Of all this, `aim_fsm` uses `get_camera_image`, `tag_detection` and the LEDs (`aim_fsm/nodes.py:175`, `aim_fsm/actuators.py:737-751`). The barrel capture code has no settle wait (`barrels/src/barrels/capture.py`, `barrels/live/barrel_live.py`).

### A2. What the vendor's documents say

- **AIM Python, AI Vision page:** `show_aivision`, `hide_aivision`, `tag_detection`, `get_data`, `has_*_barrel`, `Colordesc` (hue range 1-40, saturation range 0.10-1.00), `Codedesc`. Nothing on exposure, brightness, gain or white balance.
- **AIM WebSocket differences page:** `get_camera_image` returns "a JPEG-compressed `bytes` object". No parameters.
- **KB, Configuring Color Signatures in VEXcode AIM:** a hue range slider and a saturation range slider. No camera control.
- **Older V5 Vision Sensor** (Pixy-like): it had controls. V5 Python: `Vision(smartport, brightness, sigs)`, brightness "from 1 to 100". The PROS C API lists `vision_set_exposure`, `vision_set_white_balance`, `vision_set_auto_white_balance`, `vision_set_led`.
- **V5 AI Vision Sensor** (the AIM's closest relative): the V5 Python page has only `take_snapshot` and `installed`. The PROS C API lists one camera call, `aivision_start_awb`, and no exposure call. VEX's troubleshooting article says its auto white balance "activates each time the device is powered on"; the cure for a tinted view is to reconnect it.
- **No AIM equivalent of any of these is documented.**
- **VEX in public:** Prof. Touretzky filed three issues on VEX's library repository. #15 (2026-01-05, "camera image color is inconsistent": three robots, one desk, different colors) has no answer. In #16 a VEX collaborator (jpearman) writes of "a very low light situation causing the camera gain to be high": gain is automatic in the firmware. In #19 he writes "I don't think there's much we can do about it" and moves the talk to "the Slack channel". Firmware then: 1.0.3.

### A3. Hardware

Not found. The FCC filing exists (FCC ID UKU-RAD23, "VEX AIM Coding Robot", 2.4 GHz 802.11b/g/n), but its internal-photos document was refused (HTTP 403). No teardown was found, and VEX's feature page names no sensor, so no datasheet was opened. Small CMOS sensors usually have registers that switch auto exposure, gain and white balance off. A register existing does not mean this firmware exposes it; the code above shows it does not.

### A4. Conclusion for the project

**(c) No**, in everything public. Option (b) is open only as a question:

- *Hidden commands.* The firmware replies `cmd_unknown`, so a guessed name can be tested. It is blind guessing against closed firmware, and a wrong match could change robot state. Not without VEX or Dave saying so.
- *White balance may be one-shot at power-on,* as VEX says of the V5 sensor. This project measured that the AIM "does NOT fully auto-WB" (mean blue 134 to 73 under warm light; `barrels/docs/EXPERIMENTS.md:2541`, `constraints.md:115`). A white balance fixed at boot would look like that. Unproven for the AIM; testable in ten minutes (next step 1).

Questions for VEX, through Dave:

1. Is there any command, on `ws_cmd` or in on-robot Python, to lock auto exposure, set exposure and gain, or lock or trigger white balance? If not, can a lock be added, like `aivision_start_awb` on the V5 sensor?
2. When does white balance run on AIM: all the time, or once at power-on?
3. Which sensor? What does auto exposure meter (the whole image?), and what is the longest exposure time?
4. Is the JPEG stream the image the on-board model sees? Is the JPEG quality fixed?

For Dave: did issue #15 get an answer on Slack? If robots differ, a per-robot color fit is needed whatever VEX says.

### A5. Workarounds that need no API

| Method | Assumes | Fit here | Fails when | Cost | Changes |
|---|---|---|---|---|---|
| **Wait for auto exposure to settle**: drop frames after a scene change | the loop converges in a known time | good: the robot is stopped. Seen here: "about three seconds" after a hand leaves (`RUNBOOK.md:74`). picamera's manual sleeps 2 s "for the automatic gain control to settle", 30 s in low light. Android's camera API reports SEARCHING and CONVERGED states | the light keeps changing | 1-3 s per stop | decision only (which frame is used) |
| **Detect that exposure is still moving** from frame means | with a still robot, a brightness change means the camera is adjusting | good. Dutch Aibo Team 2005: median of a 10x10 pixel grid, sliding average over 5 frames, "fairly stable readings" | a moving object also changes the mean (then waiting is right anyway) | about 100 pixels per frame | decision only |
| **Flood with the robot's LEDs** | LED light reaches the barrel and beats the room light up close | unknown. Six RGB LEDs sit around the body; none is documented as a headlight. `aim_fsm` turns them off at start (`program.py:147`). In issue #19 a phone flashlight on a dim barrel "may cause it to be detected" (vendor detector) | far barrels; glare; exposure reacts, so it needs the settle wait | none per frame; battery | the scene, so the image |
| **Gray or white card in view** | card and barrels get the same light; card not clipped | CAMBADA fixed a white and a black patch where the camera always sees them. Here: a placed card, or a patch on the bumper if the camera sees it (not checked) | card in shadow, barrel in light; card out of view | one patch mean per frame | decision, or a software correction |
| **Known part of the scene as reference** (table, robot body) | that region is neutral or its color is known | the lower frame is mostly table (`constraints.md:64`); gray world was already measured here (`constraints.md:84`) | colored or glossy tables | one region mean per frame | decision or correction |
| **Power on under the working light** | white balance is set once at boot | free if true | white balance is continuous: no effect | one restart per place | the image |

## Part B: RoboCup

### B1. What teams fixed, and how

- **AIBO (2003-2005).** Three switches: white balance (indoor, outdoor, fluorescent), gain and shutter (three steps each). GermanTeam stored them with the color table: `camera.cfg` "must contain the settings that were active when the color table was created" (GT2004, B.1.3). rUNSWift 2003 found "white balance settings to impact greatly on the outcome of colour segmentation", used the fast shutter against blur, and in Padua saw it beat against the mains frequency ("strobes").
- **NAO, B-Human (code releases 2016-2018, section 2.8.4).** Auto white balance "should always be disabled since a change in the white balance can change the color and mess up the color calibration. On the other hand, a real change in the color temperature of the environment will have the same result." Auto exposure off under static light, "since the automation will often choose higher values than necessary, which will result in blurry images". Usual values: exposure 14 ms, gain 50-70. They wrote their own camera kernel module to add "most importantly a one time auto white balance" (appendix B).
- **Small Size League, SSL-Vision (Zickler et al. 2009).** Fixed overhead cameras. Parameters "such as white balance, exposure, or shutter speed" are set by hand in the GUI, and a color lookup table is calibrated by hand. The paper names the cost, "long setup times before as well as during the competition", and gives no accuracy numbers.
- **Middle Size League, CAMBADA (Neves, Trifan, Cunha 2014).** The closest to this project. A white and a black patch sit on the robot body, always in view. Controllers drive gain and exposure until the brightness histogram is centered, the two white-balance gains until the white patch is neutral (U = V = 127), and brightness until the black patch is black. It converges in under 100 frames (under 3 s at 30 fps) against "several minutes" by hand. In auto mode the image was overexposed and the white balance wrong, because the camera metered the whole image, including the robot's own black body.

### B2. Gains, with the numbers that exist

Few numbers were published. Stated gains: the color table stays valid (GermanTeam, B-Human); less motion blur (B-Human, rUNSWift); stable frame rate (rUNSWift 2005: auto settings gave "low frame rate ... and unstable results due to different exposures"); "the same color ranges for each object of interest independently of the lighting conditions" (CAMBADA).

One table shows the other side. rUNSWift 2005 fixed the camera and dimmed the room. With the fast shutter, ball / beacon / goal detection went from 100 / 80 / 100 % in normal light to 50 / 75 / 50 % with the main lights off and 0 / 0 / 0 % with the white lights off too. With the slow shutter the darkest case kept 20 / 20 / 60 %. A fixed camera is only as good as the light it was fixed for.

### B3. Costs, and the turn back to auto

- Calibration per venue, per field, sometimes per time of day. Mayer, Utz and Kraetzschmar (2003, abstract only): color alone is unlikely to work under changing natural light even when calibrated for each game.
- The Standard Platform League then changed the light. Rules 2017, section 1.3: "As the league moves towards natural lighting conditions, SPL fields will be placed near or under windows where possible"; "Lighting is not required to be even".
- **B-Human**, Outdoor Competition 2016: "we made our vision still work well enough by using the automatic exposure mechanism of the camera driver" (2016, 9.2.1). In 2018: "Under more natural lighting conditions, it is necessary to dynamically control the cameras' exposures during the games." They steered the camera's own auto exposure with a weighting table (5 by 5 regions in 2018, 4 by 4 in 2019): field beyond 3 m and the robot's own body get weight zero, the ball half the weight (2018, 3.2.1; 2019, 4.1.4). White balance stayed manual or one-shot.
- **rUNSWift**, 2018-2019: they dropped color tables and thresholded brightness against the local average, so "the exposure of the image may be allowed to vary. This has allowed us to enable auto exposure". The vision "no longer requires manual calibration". Stated cost: "the loss of colour information". Their public config has auto white balance and auto exposure on.
- **Dutch Aibo Team 2005**, a middle way: five color tables, each with camera settings, switched by the filtered image brightness.

### B4. Hybrid schemes

| Scheme | Assumes | Fit here | Fails when | Cost | Changes |
|---|---|---|---|---|---|
| Fixed manual settings (AIBO, B-Human indoor, SSL) | stable light; a settable camera | not possible | any light change | recalibrate per place | the image |
| One-shot white balance, then freeze (B-Human) | a trigger and a lock | only if VEX adds one, or if boot is the trigger | the light's color changes later | seconds, once per place | the image |
| Software exposure loop toward a target on a known region (CAMBADA; B-Human's weights) | settable exposure, or settable metering | not possible. Its lesson holds: whole-image metering is why a hand or a window swings this camera | not applicable | not applicable | the image |
| Auto exposure on, decision relative (rUNSWift) | the feature survives a brightness change | already this project's line: the stripe by contrast | color casts, which are white balance, not brightness | none | decision only |
| Several color range sets chosen by measured brightness (Dutch Aibo) | light falls into a few classes | fits: a warm set and a dim set, chosen from a reference region | light between classes; a misleading reference | one mean per frame | decision only |
| Exposure bracketing on a still robot (Debevec and Malik 1997) | each shot's exposure can be commanded | not possible | not applicable | 2-3 frames per look | the image |

### B5. What carries over when nothing can be locked

1. Fixing the camera was a means: it kept a fixed color table valid. Teams that could not fix the light stopped relying on a fixed table.
2. CAMBADA's loop has two halves: measure a known patch, then set the camera. The measuring half needs no API. The setting half becomes a software correction or a choice of color ranges.
3. B-Human's point about metering explains what this project sees (a hand in frame, the dark ottoman): the camera exposes for the whole image, not for the barrels. Here it cannot be told otherwise, but it can be waited out.
4. A still robot can wait for convergence and average frames. The soccer teams could not.

## Next steps, ranked

**1. One short robot session, three measurements, no new dataset.** (a) *Is white balance one-shot?* Under the warm lamp, with white paper in view, save frames with the robot already on. Power-cycle it under the same lamp and save again. If the paper's red-to-blue ratio moves clearly toward neutral, "power on under the working light" goes into `RUNBOOK.md`; if not, drop the idea. (b) *Settle time.* Record with `tm rec` while a hand enters and leaves and while the lamp is stepped, five times each way. Count frames until the mean gray stays within 3 % of its final value. Put the number in `constraints.md` row 6. (c) *LEDs.* In a dim place, barrel at 15 cm and 40 cm, LEDs all white against off, after settling. Stop if the barrel's mean changes less than the frame-to-frame noise.

**2. A settle gate in the live path (decision only).** With the number from 1(b): after the robot stops, and while the grid-median brightness or the red-to-blue ratio of the last five frames is still moving, keep the previous boxes and do not detect. This joins R2 (frame averaging, flicker on still frames). Judge it with `tools/judge.py` and `tools/report.py --gate`. Stop if flicker does not drop, or if the wait is too long live.

**3. Send the four questions of A4 to VEX through Dave.** He has the Slack channel and the open issue #15. If VEX offers a lock or a white-balance trigger, the B-Human recipe applies: one-shot white balance per place, then freeze. If the answer is no, the reference-region route (a warm and a dim range set, chosen from the table or a card) is the remaining lever, as one experiment for the logic chat under the 2026-12-02 image-correction rule.

## What I could not verify

- The image sensor and processor (FCC internal photos refused; no teardown; no datasheet read).
- Whether AIM white balance is one-shot or continuous; the settle time of this camera in frames.
- A real `ws_status` message: only the library's template was read.
- The VEXcode AIM app itself (only its KB article); the full AIM Python index; the AIM LED page and the V5 C++ Vision page (404).
- The firmware: not inspected; no undocumented command tested.
- The PROS function descriptions: from a page summary, not checked word for word.
- Whether any part of the robot body is visible in the camera frame.
- Nao Devils, Austin Villa, NUbots, Northern Bites, Tech United: not read. HTWK 2014 and 2016 reports: searched, no camera-setting statement. Neves et al. 2009 and Mayer et al. 2003: abstract only. "Five Years of SSL-Vision" and Debevec and Malik: first page only.

## References

Local code and docs (read):
- `/Users/tanush/Desktop/Celeste/vex-aim-tools/aim_fsm/camera.py`, `robot.py`, `program.py`, `actuators.py`, `nodes.py`
- `/Users/tanush/Desktop/Celeste/AIM_Websocket_Library/vex/aim.py`, `vex_messages.py`, `vex_globals.py`, `settings.json`; `README.md`, `CHANGELOG.md`
- `/Users/tanush/Desktop/Celeste/vex-aim-tools/barrels/docs/constraints.md` (lines 64, 70, 84, 115), `RUNBOOK.md` (30, 74), `EXPERIMENTS.md` (2541), `TODO.md` (71-78); `barrels/src/barrels/capture.py`; `barrels/live/barrel_live.py`

Vendor:
- VEX, AIM Python API, AI Vision. https://api.vex.com/aim/home/python/AI_Vision.html (read)
- VEX, AIM WebSocket Differences. https://api.vex.com/aim/home/websocket/websocket_api/api_differences.html (read)
- VEX-Robotics/AIM_Websocket_Library, `main`: `vex/vex_messages.py`, `vex/aim.py`. https://github.com/VEX-Robotics/AIM_Websocket_Library (read)
- Issues #15, #16, #19 of that repository. https://github.com/VEX-Robotics/AIM_Websocket_Library/issues/15 (also /16, /19) (read)
- VEX KB, Configuring Color Signatures in VEXcode AIM. https://kb.vex.com/hc/en-us/articles/35107943103636 (read)
- VEX KB, Troubleshooting the AI Vision Sensor with VEX V5. https://kb.vex.com/hc/en-us/articles/31349473074708 (read)
- VEX KB, Setting up Your Classroom Environment for Using the AI Vision Sensor. https://kb.vex.com/hc/en-us/articles/30490566350996 (read; not cited above)
- VEX KB, Features of VEX AIM. https://kb.vex.com/hc/en-us/articles/35994363720340-Features-of-VEX-AIM (read)
- VEX, V5 Python, Vision Sensor. https://api.vex.com/v5/home/python/Vision/Vision.html (read)
- VEX, V5 Python, AI Vision. https://api.vex.com/v5/home/python/Vision/AiVision.html (read)
- PROS (Purdue), AI Vision and Vision Sensor C API. https://pros.cs.purdue.edu/v5/pros-4/group__c-aivision.html and https://pros.cs.purdue.edu/v5/pros-4/group__c-vision.html (read as page summaries)
- FCC ID UKU-RAD23, VEX AIM Coding Robot. https://fccid.io/UKU-RAD23 (listing read; internal photos not opened)

Camera behavior:
- picamera 1.13, Basic Recipes, 3.5 "Capturing consistent images" and 3.7 "Capturing in low light". https://picamera.readthedocs.io/en/release-1.13/recipes1.html (read)
- Android, CaptureResult, CONTROL_AE_STATE. https://developer.android.com/reference/android/hardware/camera2/CaptureResult (read in part)

RoboCup:
- Neves, Trifan, Cunha. Self-calibration of Colormetric Parameters in Vision Systems for Autonomous Soccer Robots. RoboCup 2013, LNAI 8371, 183-194. https://sweet.ua.pt/an/publications/2014d.pdf (read)
- Röfer et al. B-Human Team Report and Code Release 2016, 2017, 2018, 2019. https://b-human.de/downloads/publications/2016/coderelease2016.pdf , https://b-human.de/downloads/publications/2017/coderelease2017.pdf , https://b-human.de/downloads/publications/2018/CodeRelease2018.pdf , https://b-human.de/downloads/publications/2019/CodeRelease2019.pdf (read: the camera sections cited)
- Röfer et al. B-Human 2019: Complex Team Play Under Natural Lighting Conditions. https://b-human.de/downloads/publications/2019/Winner2019.pdf (read in part; not cited above)
- RoboCup SPL Rule Book 2017, section 1.3. https://spl.robocup.org/wp-content/uploads/downloads/Rules2017.pdf (read)
- rUNSWift Team Report 2019, section 3.1. https://LiangdeLI.github.io/papers/rUNSWift_Team_Report_2019.pdf (read). rUNSWift Team Paper 2018 (read from text extracted by a sister agent; URL not recorded)
- rUNSWift documentation, Camera Settings. https://runswift.readthedocs.io/en/2019/game_preparation/calibration/calibration_camera_settings.html (read)
- Sianty. rUNSWift RoboCup Challenges 2005, UNSW thesis, sections 3.3-3.5 (read from a sister agent's text; URL not recorded)
- Chen et al. Rise of the AIBOs III, rUNSWift 2003 report, section 2.2.1 (same; URL not recorded)
- Röfer et al. GermanTeam RoboCup 2004 report, appendix B.1.3 (same; URL not recorded)
- Sturm, Visser, Wijngaards. Dutch Aibo Team: Technical Report RoboCup 2005, section 4.1. https://staff.fnwi.uva.nl/a.visser/publications/DAT2005TechReport.pdf (read from a copy a sister agent downloaded; the URL is the search result with the same title)
- Zickler, Laue, Birbach, Wongphati, Veloso. SSL-Vision: The Shared Vision System for the RoboCup Small Size League. RoboCup 2009. https://www.cs.cmu.edu/~mmv/papers/09robocup-sslvision.pdf (read)
- Zickler et al. Five Years of SSL-Vision. https://www.b-human.de/downloads/publications/2013/five_years_of_ssl-vision-impact_and_development.pdf (first page only; not cited above)
- Mayer, Utz, Kraetzschmar. Playing Robot Soccer under Natural Light: A Case Study. RoboCup 2003. https://link.springer.com/doi/10.1007/978-3-540-25940-4_21 (abstract)
- Neves, Cunha, Pinho, Pinheiro. Autonomous configuration of parameters in robotic digital cameras. IbPRIA 2009, LNCS 5524 (abstract; no working URL found; not cited above)
- Debevec, Malik. Recovering High Dynamic Range Radiance Maps from Photographs. SIGGRAPH 1997 (first page only; URL not recorded)
