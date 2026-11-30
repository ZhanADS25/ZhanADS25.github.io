# Arduino lab experiments

Lab work for **Introduction to Robotics and Mechatronics** (KBTU). Every experiment was first simulated in Tinkercad Circuits and then assembled on a real Arduino Uno.

| No. | Sketch | What it does |
|---|---|---|
| 1 | [`01_led_blink.ino`](01_led_blink.ino) | Blinks the built-in LED on pin 13, 1 s on / 1 s off |
| 2 | [`02_led_button.ino`](02_led_button.ino) | Pushbutton on pin 2 (pull-down) switches the LED |
| 3 | [`03_analog_in_out_serial.ino`](03_analog_in_out_serial.ino) | Potentiometer on A0 sets LED brightness on pin 9, values printed to Serial |
| 4 | [`04_ultrasonic_distance_leds.ino`](04_ultrasonic_distance_leds.ino) | HC-SR04 (TRIG 7, ECHO 6) measures distance; 0–3 LEDs light up as an object gets closer |
| 5 | [`05_temperature_sensor_leds.ino`](05_temperature_sensor_leds.ino) | Analog temperature sensor on A2; LEDs show cold / fine / hot |
| 6 | [`06_sensor_calibration.ino`](06_sensor_calibration.ino) | Records sensor min/max during the first 5 s, then maps readings to LED brightness |
| 7 | [`07_led_fading_pwm.ino`](07_led_fading_pwm.ino) | Fades an LED in and out with PWM |
| 8 | [`08_servo_potentiometer.ino`](08_servo_potentiometer.ino) | Servo angle follows a potentiometer |
| 9 | [`09_servo_sweep.ino`](09_servo_sweep.ino) | Servo sweeps 0–180° and back |
| 10 | [`10_two_ultrasonic_servo_follower.ino`](10_two_ultrasonic_servo_follower.ino) | Two ultrasonic sensors; the servo turns toward the closer object (limited to 0–160°) |

Project page: https://zhanads25.github.io/portfolio/arduino-labs/
