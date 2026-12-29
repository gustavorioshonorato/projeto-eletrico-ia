---
name: iec-60034-motor-data
description: Reads and specifies a three-phase motor following IEC 60034, with power, efficiency, duty, insulation, IP and torque, and prepares its catalogue entry. Use when registering a motor, checking a nameplate or replacing a motor on site.
---
# Motor data

The nameplate rules the protection setting. The catalogue is for designing before the motor arrives.

## Standard
IEC 60034-1:2022 (rating and performance), 60034-5 (IP), 60034-30-1:2025 (efficiency classes, with IE5). In Brazil, ABNT NBR 17094-1:2018, confirmed in 2023. The minimum efficiency for sale in the country is set by ordinance: confirm the one in force.

## Inputs
- Power in kW and cv, poles, voltage, frequency and connection.
- In, Ip/In, efficiency and power factor at full load, with a data sheet.
- Duty: S1 continuous, S3 intermittent and others. Starts per hour.
- Environment: temperature, altitude, IP, hazardous area, cleaning.
- Load: torque curve and inertia.

## Step by step
1. Check the current: I = P/(√3·V·cosφ·η), with P in W at the shaft. More than 5 % away from the catalogue needs an explanation.
2. Torque: T = 9550·P/n, with P in kW, n in rpm and T in N·m.
3. Supply voltage against connection: a 220/380 V motor is connected in star on a 380 V supply.
4. Class F insulation with class B temperature rise gives thermal margin and life.
5. Above 40 °C or 1000 m, derate using the manufacturer's table.
6. The service factor is not design power. At 1.15 the motor runs hotter and loses life.
7. With a drive: look at minimum speed with self-ventilation, insulation for voltage peaks and bearing current.
8. Save it in the catalogue with manufacturer, document and page. The program requires `codigo` (code), `cv`, `kw`, `polos` (poles), `i`, `ip_in`, `rendimento` (efficiency), `fp` (power factor) and `carcaca` (frame).

## Calculation: mill, 3 cv (2.2 kW), 4 poles, 380 V
- I = 2200/(√3 × 380 × 0.80 × 0.875) = 4.78 A. The catalogue gives 4.76 A: it matches.
- T at 1720 rpm: 9550 × 2.2/1720 = 12.2 N·m.
- Starting with Ip/In = 7.4: 35.2 A.
- At 440 V, the catalogue's `corrente(v)` method divides by the voltage: 4.76 × 380/440 = 4.11 A. Only valid for a motor wound for 440 V.

## Site traps
- Setting the overload from the design and forgetting the nameplate of the motor that arrived.
- 3 cv rounded to 2.2 kW, then back to 3 cv from another table.
- A 60 Hz motor bought for 50 Hz: speed, current and flow change.
- Terminal box links in delta on a 380 V supply. It burns in the first hour.

## Reject if
- The entry has no document and page.
- Current, efficiency and power factor don't match in the formula.
- The list says "3 cv motor" and omits poles, voltage, IP and duty.
- A motor on a drive at a continuous 10 Hz with no forced ventilation or manufacturer approval.

## In the program
- Checks: required catalogue fields and motor breaker range against the current. Converts the 380 V current to the project voltage.
- Doesn't check: whether I, η and cosφ agree, duty, altitude, temperature, torque and connection.

## Needs a person
Measure insulation and loaded current at commissioning. The manufacturer approves use with a drive, at altitude and in Ex areas.
