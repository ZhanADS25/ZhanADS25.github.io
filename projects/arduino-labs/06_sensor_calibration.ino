// Experiment 6: analog sensor calibration during the first 5 seconds
// Introduction to Robotics and Mechatronics, KBTU. Simulated in Tinkercad, then built on an Arduino Uno.

const int sensorPin = A0;
const int ledPin = 9;

int sensorValue = 0;
int sensorMin = 1023;
int sensorMax = 0;

void setup()
{
  pinMode(ledPin, OUTPUT);

  while (millis() < 5000)
  {
    sensorValue = analogRead(sensorPin);

    if (sensorValue > sensorMax)
      sensorMax = sensorValue;

    if (sensorValue < sensorMin)
      sensorMin = sensorValue;
  }
}

void loop()
{
  sensorValue = analogRead(sensorPin);
  sensorValue = map(sensorValue, sensorMin, sensorMax, 0, 255);
  sensorValue = constrain(sensorValue, 0, 255);
  analogWrite(ledPin, sensorValue);
  delay(10);
}
