// Experiment 5: analog temperature sensor with LED indicator
// Introduction to Robotics and Mechatronics, KBTU. Simulated in Tinkercad, then built on an Arduino Uno.

const int hot = 87;
const int cold = 75;

void setup() {
  pinMode(A2, INPUT);
  pinMode(2, OUTPUT);
  pinMode(3, OUTPUT);
  pinMode(4, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  int sensor = analogRead(A2);
  float voltage = (sensor / 1024.0) * 5.0;
  float tempC = (voltage - .5) * 100;
  float tempF = (tempC * 1.8) + 32;

  Serial.print("temp: ");
  Serial.print(tempF);

  if (tempF < cold) {
    digitalWrite(2, HIGH);
    digitalWrite(3, LOW);
    digitalWrite(4, LOW);
    Serial.println(" It's Cold.");
  }
  else if (tempF >= hot) {
    digitalWrite(2, LOW);
    digitalWrite(3, LOW);
    digitalWrite(4, HIGH);
    Serial.println(" It's Hot.");
  }
  else {
    digitalWrite(2, LOW);
    digitalWrite(3, HIGH);
    digitalWrite(4, LOW);
    Serial.println(" It's Fine.");
  }

  delay(10);
}
