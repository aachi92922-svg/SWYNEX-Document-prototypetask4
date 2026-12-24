# Sensor Monitor: Virtual Prototype

This is a paper design. **Nothing was built or connected.** All data is synthetic.

## Virtual wiring (Arduino Uno)

```mermaid
flowchart LR
    V[Voltage sensor module] -->|signal to A0| U[Arduino Uno]
    C[Current sensor module] -->|signal to A1| U
    T[Temperature sensor module] -->|signal to A2| U
    U -->|D8| R[Red ALERT LED + 220 ohm]
    U -->|D9| Y[Yellow ERROR LED + 220 ohm]
    R --> G[GND]
    Y --> G
```

Each sensor module also connects to 5V and GND. Pin details are in wiring.csv.

## Signal conversion (design only)
The modules are assumed to give 0-5 V. The Uno reads this as 0-1023.

    value = reading * 100 / 1023

## How it would work
1. Read one sensor.
2. Missing or invalid: ERROR, yellow LED on.
3. value > threshold: ALERT, red LED on.
4. Otherwise: NORMAL, both LEDs off.

The LED behaviour is a design and is not simulated in the code.

## Limitations
- Not physically built; wiring and parts are untested.
- The modules are generic, not real part numbers.
- **Never connect 100 V or a high current to an Arduino pin.** Real hardware would need suitable isolated sensor modules and a qualified person to check it.
- An ADC reading alone cannot reliably show a disconnected sensor.
- No calibration, noise filtering, hysteresis or timing.
