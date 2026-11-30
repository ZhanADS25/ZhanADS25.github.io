// Experiment 9: servo sweep 0-180 degrees
// Introduction to Robotics and Mechatronics, KBTU. Simulated in Tinkercad, then built on an Arduino Uno.

#include <Servo.h>

Servo myservo;

int pos = 0;

void setup()
{
  myservo.attach(9);
}

void loop()
{
  for (pos = 0; pos <= 180; pos += 1)
  {
    myservo.write(pos);
    delay(15);
  }

  for (pos = 180; pos >= 0; pos -= 1)
  {
    myservo.write(pos);
    delay(15);
  }
}
