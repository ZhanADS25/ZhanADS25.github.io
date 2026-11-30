// Experiment 10: two ultrasonic sensors and a servo that turns toward the closer object
// Introduction to Robotics and Mechatronics, KBTU. Simulated in Tinkercad, then built on an Arduino Uno.

#include <Servo.h>

Servo myservo;

const int echopin1 = 10;
const int trigpin1 = 11;
const int echopin2 = 12;
const int trigpin2 = 13;
const int servo = 9;

long Rightduration, Leftduration, Rightinch, Leftinch;

int threshold = 10;
int angle = 80;

void setup()
{
  myservo.attach(9);
}

void loop()
{
  pinMode(trigpin1, OUTPUT);
  digitalWrite(trigpin1, LOW);
  delayMicroseconds(3);
  digitalWrite(trigpin1, HIGH);
  delayMicroseconds(5);
  digitalWrite(trigpin1, LOW);
  Rightduration = pulseIn(echopin1, HIGH);

  pinMode(trigpin2, OUTPUT);
  digitalWrite(trigpin2, LOW);
  delayMicroseconds(3);
  digitalWrite(trigpin2, HIGH);
  delayMicroseconds(5);
  digitalWrite(trigpin2, LOW);
  Leftduration = pulseIn(echopin2, HIGH);

  Rightinch = microsecondsToInches(Rightduration);
  Leftinch = microsecondsToInches(Leftduration);

  follow();
}

long microsecondsToInches(long microseconds)
{
  return microseconds / 74 / 2;
}

void follow()
{
  if (Leftinch <= threshold || Rightinch <= threshold)
  {
    if (Leftinch + 2 < Rightinch)
    {
      angle = angle - 2;
    }

    if (Rightinch + 2 < Leftinch)
    {
      angle = angle + 2;
    }
  }

  if (angle > 160)
  {
    angle = 160;
  }

  if (angle < 0)
  {
    angle = 0;
  }

  myservo.write(angle);
}
