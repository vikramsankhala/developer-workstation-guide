# Laboratory 22: Innovation and product prototyping

Prototype the riskiest assumption first, in the cheapest form that can prove it wrong.

**Time:** about 7 hours  
**Environment:** Labs\Innovation\.venv

## The case

Learners keep asking whether the computer room is free. The studio wants a low-cost occupancy and temperature board by the door.

## You will be able to

- Move from sketch to 3D part
- Publish sensor messages
- Visualise and alert
- Respect privacy by design

## Worked laboratory

File: [`room_status.py`](room_status.py)

Output from the Linux test run:

```text
{"topic": "mgs/room1/status", "motion": 0, "temp": 27.2, "state": "free"}
{"topic": "mgs/room1/status", "motion": 1, "temp": 27.5, "state": "busy"}
{"topic": "mgs/room1/status", "motion": 0, "temp": 27.4, "state": "busy"}
{"topic": "mgs/room1/status", "motion": 0, "temp": 27.6, "state": "busy"}
{"topic": "mgs/room1/status", "motion": 1, "temp": 27.6, "state": "busy"}
{"topic": "mgs/room1/status", "motion": 0, "temp": 27.1, "state": "busy"}
{"topic": "mgs/room1/status", "motion": 0, "temp": 27.0, "state": "busy"}
{"topic": "mgs/room1/status", "motion": 0, "temp": 27.8, "state": "free"}
{"topic": "mgs/room1/status", "motion": 0, "temp": 27.3, "state": "free"}
```

The room stays busy through short still periods and becomes free only after three quiet readings. No image or identity is collected.

**Prompt for an AI coding assistant**

```text
Connect room_status.py to a local Mosquitto broker with a retained status message and a last-will message for offline. Show what the door display reads when the sensor is unplugged.
```

**Verify:** When the publisher is killed, the display must say offline, not free.

## Costs

### Free

- FreeCAD, NumPy, trimesh, Paho MQTT, OpenCV, MediaPipe, Penpot, OpenSCAD, Blender, Sweet Home 3D, MeshLab, PrusaSlicer, Cura, QGIS, Node-RED, ThingsBoard Community, Mosquitto, Home Assistant, Grafana OSS, InfluxDB open source, OpenPLC, ROS 2, Gazebo, Webots

### Free tier or free with conditions

- Figma Starter
- Grafana Cloud Free with short retention
- Penpot, InfluxDB and ThingsBoard offer hosted services (check vendor terms)

### Paid options

- Figma Professional from USD 16 per full seat a month billed annually
- Grafana Cloud Pro from USD 19 a month plus usage
- ThingsBoard professional edition
- Home Assistant cloud subscription
- SolidWorks and Fusion commercial use
- Printers, filament and sensors

## Software tutorials

### Free

#### freecad

*Lite · Scoop*

**Case.** Design a wall box for the sensor.

Steps, not run:

1. Sketch the base, constrain fully and pad it.
2. Pocket the inside and add two screw holes.
3. Export STL and save the parametric file.

**Check.** Changing wall thickness updates the part without errors.

#### numpy

*Lite · Python wheel*

**Case.** Smooth noisy temperature readings.

File: [`tools/case_numpy.py`](tools/case_numpy.py)

```python
import numpy as np
x=np.array([27,27.2,35,27.1,27.3,27.2])
print([float(np.median(x[max(i-1,0):i+2]).round(2)) for i in range(len(x))])
```

Output from the Linux test run:

```text
[27.1, 27.2, 27.2, 27.3, 27.2, 27.25]
```

**Check.** The 35 degree spike disappears.

#### trimesh

*Lite · Python wheel*

**Case.** Check a printable part before slicing.

File: [`tools/case_trimesh.py`](tools/case_trimesh.py)

```python
import trimesh
b=trimesh.creation.box((60,40,20))
print(b.is_watertight, b.volume, b.extents.tolist())
```

Output from the Linux test run:

```text
True 48000.0 [60.0, 40.0, 20.0]
```

**Check.** Watertight with 48000 cubic mm.

#### paho-mqtt

*Lite · Python wheel*

**Case.** Subscribe the door display to the room topic.

Steps, not run:

1. Create mqtt.Client(mqtt.CallbackAPIVersion.VERSION2).
2. Set a will of offline, connect to localhost and publish retained status.
3. Subscribe in a second script and print messages.

**Check.** A late subscriber immediately receives the retained state.

#### opencv-python

*Full · Python wheel*

**Case.** Count blobs on a test bench without storing faces.

File: [`tools/case_opencv-python.py`](tools/case_opencv-python.py)

```python
import cv2, numpy as np
f=np.zeros((120,160),np.uint8); cv2.circle(f,(40,60),15,255,-1); cv2.circle(f,(110,60),15,255,-1)
print(len(cv2.findContours(f,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0]))
```

Output from the Linux test run:

```text
2
```

**Check.** Two objects.

#### mediapipe

*Full · Python wheel*

**Case.** A touch-free kiosk gesture, tested with consenting volunteers.

Steps, not run:

1. Download the hand landmarker model file and record its source.
2. Run on webcam frames without saving video.
3. Measure recognition across lighting conditions.

**Check.** Failure cases are listed and a button alternative exists.

**Cost and limits.** Check supported Python versions.

#### Penpot

*Manual / server / web*

**Case.** Design the door screen with the team.

Steps, not run:

1. Create a frame at the display resolution.
2. Make free, busy and offline states as components.
3. Test readability from three metres.

**Check.** State is clear without relying on colour alone.

#### OpenSCAD

*Manual / server / web*

**Case.** A box generated from numbers.

PowerShell, not run:

```powershell
'w=60;difference(){cube([w,40,20]);translate([2,2,2])cube([w-4,36,20]);}' | Set-Content box.scad
openscad -o box.stl box.scad
```

**Check.** STL renders and changing w resizes it.

#### Blender

*Manual / server / web*

**Case.** Show the client the box mounted on a wall.

Steps, not run:

1. Import the STL and set units to millimetres.
2. Add a wall plane, light and camera.
3. Render one image.

**Check.** Dimensions match the CAD model.

#### Sweet Home 3D

*Manual / server / web*

**Case.** Plan sensor placement in the room.

Steps, not run:

1. Draw walls to measured sizes.
2. Place desks and the door.
3. Mark sensor field of view.

**Check.** Dead zones are identified.

#### MeshLab

*Manual / server / web*

**Case.** Repair a scanned bracket.

Steps, not run:

1. Import the mesh and remove duplicate vertices.
2. Close small holes.
3. Export with units noted.

**Check.** The mesh is manifold.

#### PrusaSlicer

*Manual / server / web*

**Case.** Prepare the print with a time and filament estimate.

Steps, not run:

1. Import STL, choose printer and material profile.
2. Slice and read estimates.
3. Preview layers for unsupported spans.

**Check.** Estimate is recorded in the bill of materials.

#### Cura

*Manual / server / web*

**Case.** A partner lab uses a different printer.

Steps, not run:

1. Select their printer profile.
2. Slice the same STL.
3. Compare time and supports.

**Check.** Both G-code files are labelled with printer and material.

#### QGIS

*Manual / server / web*

**Case.** Map where learners travel from, without addresses.

Steps, not run:

1. Load ward boundaries and counts per ward.
2. Style as a graduated map.
3. Suppress wards with fewer than five learners.

**Check.** No individual can be located.

#### Node-RED

*Manual / server / web*

**Case.** Wire sensor topic to a message alert.

Steps, not run:

1. Add an mqtt-in node, a switch node and a debug node.
2. Alert when temperature exceeds the limit for five minutes.
3. Export the flow JSON into Git.

**Check.** A simulated message triggers once, not continuously.

#### Mosquitto

*Manual / server / web*

**Case.** A local broker with passwords.

PowerShell, not run:

```powershell
mosquitto_passwd -c passwd sensor1
mosquitto -c mosquitto.conf -v
mosquitto_sub -u sensor1 -P $env:MQTT_PW -t "mgs/#" -v
```

**Check.** An anonymous client is refused.

#### OpenPLC

*Manual / server / web*

**Case.** Teach ladder logic for a fan interlock.

Steps, not run:

1. Write ladder logic in the editor.
2. Simulate inputs.
3. Document the safe state on power loss.

**Check.** Fan stops when the emergency input opens.

#### ROS 2

*Manual / server / web*

**Case.** A delivery rover idea for lab kits.

PowerShell, not run:

```powershell
ros2 run demo_nodes_cpp talker
ros2 topic echo /chatter
```

**Check.** Messages arrive; use the Windows or WSL install as documented.

#### Gazebo

*Manual / server / web*

**Case.** Test the rover before building it.

Steps, not run:

1. Load a differential drive example world.
2. Drive with velocity commands.
3. Record collisions.

**Check.** A route completes three times in simulation.

**Cost and limits.** Linux or WSL is the usual path.

#### Webots

*Manual / server / web*

**Case.** A classroom robot simulator on Windows.

Steps, not run:

1. Open a sample world.
2. Write a Python controller for obstacle avoidance.
3. Time a lap.

**Check.** No collision over ten runs.

### Free tier

#### Figma

*Manual / server / web*

**Case.** A client's designer works in Figma.

Steps, not run:

1. Open the shared file on the Starter plan.
2. Comment on frames and export SVG assets.
3. Keep a local export of final screens.

**Check.** Assets are available without the service.

**Cost and limits.** Free Starter has file limits; full seats are paid.

#### ThingsBoard

*Manual / server / web*

**Case.** Manage 20 devices with dashboards.

Steps, not run:

1. Run the community edition in a container.
2. Register a device and send telemetry with its token.
3. Build a dashboard card.

**Check.** Revoking the token stops data.

**Cost and limits.** Community edition is free; professional and cloud editions are paid.

#### Home Assistant

*Manual / server / web*

**Case.** Show room status beside the lights and fans.

Steps, not run:

1. Run in a supported install on a spare device.
2. Add the MQTT integration and a sensor entity.
3. Automate fan off after the room is free.

**Check.** Manual override still works.

**Cost and limits.** Software is free; the cloud convenience service is paid.

#### Grafana

*Manual / server / web*

**Case.** A weekly occupancy chart for the director.

Steps, not run:

1. Add the time-series data source.
2. Panel of busy minutes per day with an alert on missing data.
3. Export dashboard JSON.

**Check.** A silent sensor raises an alert.

**Cost and limits.** Open source is free to self-host; Cloud has free and paid plans.

#### InfluxDB

*Manual / server / web*

**Case.** Store a year of readings.

Steps, not run:

1. Create a database with a retention period in a local container.
2. Write points in line protocol with a room tag.
3. Query hourly means.

**Check.** Counts match the number of messages sent.

**Cost and limits.** Editions differ; confirm which is free for your use.

## Pitfalls

- Cameras in classrooms raise consent questions; prefer non-identifying sensors
- An open MQTT broker is an open door
- Prototypes are mistaken for products

## Checkpoint

1. Why hold the busy state?
2. Why a last-will message?
3. Riskiest assumption first means?

<details><summary>Answers</summary>

1. People sit still; one quiet reading is not an empty room.
2. So failure is visible.
3. Test what would kill the idea before polishing.

</details>
