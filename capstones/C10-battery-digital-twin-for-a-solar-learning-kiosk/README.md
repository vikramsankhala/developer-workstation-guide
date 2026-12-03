# Capstone 10: Battery digital twin for a solar learning kiosk

Teaching case MGS-C10. The client and figures are fictional.

**Client:** A fictional rural programme, Roshni Kiosks  
**Effort estimate:** 8 weeks, three people  
**Laboratories:** Simulation (17), Electronics (18), Innovation (22), Finance (05), Statistics (15)

Kiosks go dark on cloudy days. Before buying bigger batteries for 40 sites, the programme wants a model that predicts blackout hours and compares the cost of three designs.

## 1. Frame

- Model calibrated against at least two weeks of measured data
- Blackout hours reported with a range
- Lifetime cost with replacement assumptions shown
- Field changes only by qualified technicians

## 2. Design

```text
Sun and load data  ->  Energy model  ->  Calibrate with logger  ->  Compare designs  ->  Pilot and monitor
(operate, measure and feed corrections back)
```

| Decision | Choice and reason |
|---|---|
| Fidelity | Hourly energy balance first; PyBaMM only to study cell behaviour |
| Data | Voltage and current logger at two pilot sites |
| Choice | Cheapest design meeting the blackout limit in the cloudy scenario |

## 3. Build

Tested core: [`kiosk_twin.py`](kiosk_twin.py). It uses synthetic data.

```text
small     Rs 38000  service hours lost per year: median 200 (5-95%: 144-302)
battery+  Rs 52000  service hours lost per year: median 28 (5-95%: 11-92)
balanced  Rs 50000  service hours lost per year: median 7 (5-95%: 0-35)
```

## 4. Test and accept

- Energy conservation check on every step
- Hold out the second pilot site from calibration and predict it
- Sensitivity to panel dirt, battery ageing and load growth

## 5. Deploy

### Free and free-tier route

- Model and dashboard run on a studio PC; sites send readings by MQTT when connected
- QGIS map of site status

### Paid route

- Hardware, installation and maintenance visits
- Cloud IoT platform and mobile data plans

## 6. Operate after deployment

- Weekly: compare predicted with measured blackout hours
- Recalibrate when error exceeds the agreed bound
- Battery health trend triggers a technician visit before failure
- End of life: documented battery take-back and recycling

## 7. Risks and safeguards

| Problem | Safeguard |
|---|---|
| Battery fire or shock | Certified packs, fusing, qualified installers |
| Model trusted beyond data | Range and calibration date on every chart |
| Site theft or damage | Alerts on silence and a local contact |

## 8. Hand-over pack

- Calibrated model with residual plots
- Design comparison with costs
- Pilot monitoring plan

The deployment and operation steps are design guidance and have not been rehearsed.
