// Experiment 1: LED blinking (built-in LED on pin 13)
// Introduction to Robotics and Mechatronics, KBTU. Simulated in Tinkercad, then built on an Arduino Uno.

void setup() {
  pinMode(13, OUTPUT);
}

void loop() {
  digitalWrite(13, HIGH);
  delay(1000);

  digitalWrite(13, LOW);
  delay(1000);
}
