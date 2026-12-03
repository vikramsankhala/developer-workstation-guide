# Capstone 5: Smart classroom occupancy and comfort monitor

Teaching case MGS-C05. The client and figures are fictional.

**Client:** Meridian Ghat Studio (its own rooms)  
**Effort estimate:** 6 weeks, two people  
**Laboratories:** Innovation (22), Electronics (18), Simulation (17), Core (01), Reproducibility (21)

Fans run in empty rooms and one room overheats at 3 pm. The studio wants a non-camera sensor, a door display and a record that shows whether changes helped.

## 1. Frame

- No cameras or microphones
- Door shows offline when the sensor fails
- Readings kept 90 days
- Fan control can always be overridden by hand

## 2. Design

```text
PIR and temperature  ->  Microcontroller  ->  MQTT broker  ->  Rules and store  ->  Door display and chart
(operate, measure and feed corrections back)
```

| Decision | Choice and reason |
|---|---|
| Sensor | Passive infrared and temperature only |
| Transport | Mosquitto with per-device passwords on a separate network |
| Safety | Low-voltage prototype; mains switching only by a qualified electrician with certified relays |

## 3. Build

Tested core: [`edge_rules.py`](edge_rules.py). It uses synthetic data.

```text
minute 15: FREE
sensor silent for 5 min: OFFLINE
rejected: sensor range
rows stored 16
```

## 4. Test and accept

- Bench: 48-hour soak with the sensor unplugged twice
- Field: one week of manual headcounts against sensor state
- Security: anonymous broker connection must fail

## 5. Deploy

### Free and free-tier route

- Mosquitto, Node-RED and Grafana OSS on a spare PC or single-board computer
- Export flows and dashboards to Git after every change

### Paid route

- Grafana Cloud paid tier or a managed IoT platform
- Enclosure manufacture and certified smart switches

## 6. Operate after deployment

- Heartbeat alert after two missed minutes
- Monthly sensor check against a reference thermometer
- Firmware updates on one device first, with the previous image kept
- Decommission: wipe credentials, delete data, recycle boards

## 7. Risks and safeguards

| Problem | Safeguard |
|---|---|
| Learners feel watched | No cameras; notice on the door; data are room-level |
| Network compromise | Separate network and unique passwords |
| Electrical hazard | No student or staff work on mains wiring |

## 8. Hand-over pack

- Schematic, firmware and enclosure files
- Dashboard export and runbook
- Before-and-after energy note with its limits

The deployment and operation steps are design guidance and have not been rehearsed.
