# TRIGGER 444: autonomous firefighting robot — firmware

ESP32-WROOM-32U firmware (Arduino C++) of an autonomous robot that finds an open flame, drives up to it and puts it out with a water pump.

**File:** [`fire_robot.ino`](fire_robot.ino)

## Logic (runs every 50 ms)

| Flame sensors | Distance | Robot does |
|---|---|---|
| none | any | stops, pump off |
| left | any | turns left |
| right | any | turns right |
| center | over 25 cm | drives forward |
| center | 25 cm or less | stops; pump, LED and buzzer on |

## Pin map (ESP32 GPIO)

| Peripheral | GPIO |
|---|---|
| L298N IN1 / IN2 / IN3 / IN4 | 26 / 27 / 14 / 12 |
| KY-026 flame sensor left / center / right | 5 / 17 / 16 |
| HC-SR04 TRIG / ECHO | 19 / 18 |
| Relay (water pump) | 4 |
| LED / buzzer | 21 / 22 |

Motor speeds are set by `motorSpeed` (100) and `turnSpeed` (120); the stop distance by `STOP_DISTANCE` (25 cm). Serial debug at 115200 baud, Bluetooth name `FireRobot`.

Project page: https://zhanads25.github.io/portfolio/firefighting-robot/
