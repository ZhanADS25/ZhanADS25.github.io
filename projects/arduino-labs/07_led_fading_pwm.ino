// Experiment 7: LED fading with PWM
// Introduction to Robotics and Mechatronics, KBTU. Simulated in Tinkercad, then built on an Arduino Uno.

int ledPin = 9;

void setup()
{
}

void loop()
{
  for (int fadeValue = 0; fadeValue <= 255; fadeValue += 5)
  {
    analogWrite(ledPin, fadeValue);
    delay(30);
  }

  for (int fadeValue = 255; fadeValue >= 0; fadeValue -= 5)
  {
    analogWrite(ledPin, fadeValue);
    delay(30);
  }
}
