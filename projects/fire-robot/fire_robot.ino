// ============================================================
// TRIGGER 444 — autonomous firefighting robot
// ESP32-WROOM-32U · L298N · 3× KY-026 · HC-SR04 · relay + pump
// Simple version (no state machine): sensor → action
// Authors: Baltabay Zhan, Aimurat Aididar
// ============================================================

#include <BluetoothSerial.h>
BluetoothSerial SerialBT;

/* ================= L298N ================= */
#define IN1 26
#define IN2 27
#define IN3 14
#define IN4 12

/* ================= PUMP / ALERT ================= */
#define PUMP_PIN   4    // relay → water pump
#define LED_PIN    21
#define BUZZER_PIN 22

/* ================= ULTRASONIC ================= */
#define TRIG_PIN 19
#define ECHO_PIN 18

/* ================= FLAME SENSORS ================= */
// KY-026: HIGH = flame, LOW = no flame
#define FLAME_LEFT   5
#define FLAME_CENTER 17
#define FLAME_RIGHT  16

/* ================= SETTINGS ================= */
#define STOP_DISTANCE 25  // cm

// Motor speed: 0 = stop, 255 = max
//   80-100  = slow
//   120-150 = medium
//   180-220 = fast
int motorSpeed = 100;
int turnSpeed  = 120;

bool pumpActive = false;


/* ================= MOTORS ================= */
void stopMotors() {
  analogWrite(IN1, 0); analogWrite(IN2, 0);
  analogWrite(IN3, 0); analogWrite(IN4, 0);
}
void moveForward() {
  analogWrite(IN1, motorSpeed); analogWrite(IN2, 0);
  analogWrite(IN3, motorSpeed); analogWrite(IN4, 0);
}
void moveBackward() {
  analogWrite(IN1, 0); analogWrite(IN2, motorSpeed);
  analogWrite(IN3, 0); analogWrite(IN4, motorSpeed);
}
void turnLeft() {
  analogWrite(IN1, turnSpeed); analogWrite(IN2, 0);
  analogWrite(IN3, 0);         analogWrite(IN4, turnSpeed);
}
void turnRight() {
  analogWrite(IN1, 0);         analogWrite(IN2, turnSpeed);
  analogWrite(IN3, turnSpeed); analogWrite(IN4, 0);
}


/* ================= RANGEFINDER ================= */
long getDistance() {
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, HIGH);
  long dur = pulseIn(ECHO_PIN, HIGH, 25000);
  if (dur == 0) return 999;
  return dur * 0.034 / 2;
}


/* ================= PUMP ================= */
void pumpOn() {
  if (!pumpActive) {
    digitalWrite(PUMP_PIN, HIGH);
    digitalWrite(LED_PIN, HIGH);
    digitalWrite(BUZZER_PIN, HIGH);
    pumpActive = true;
  }
}
void pumpOff() {
  if (pumpActive) {
    digitalWrite(PUMP_PIN, LOW);
    digitalWrite(LED_PIN, LOW);
    digitalWrite(BUZZER_PIN, LOW);
    pumpActive = false;
  }
}


/* ================= SETUP ================= */
void setup() {
  Serial.begin(115200);
  delay(500);

  pinMode(IN1, OUTPUT); pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT); pinMode(IN4, OUTPUT);
  pinMode(PUMP_PIN, OUTPUT);
  pinMode(LED_PIN, OUTPUT);
  pinMode(BUZZER_PIN, OUTPUT);
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  pinMode(FLAME_LEFT,   INPUT);
  pinMode(FLAME_CENTER, INPUT);
  pinMode(FLAME_RIGHT,  INPUT);

  digitalWrite(PUMP_PIN, LOW);
  digitalWrite(LED_PIN, LOW);
  digitalWrite(BUZZER_PIN, LOW);
  stopMotors();

  SerialBT.begin("FireRobot");

  Serial.println("=== FIRE ROBOT ===");
  Serial.println("L=GPIO5  C=GPIO17  R=GPIO16");
  Serial.println("HIGH=flame  LOW=no flame");
  Serial.println();
}


/* ================= LOOP ================= */
void loop() {
  // 1. Read all sensors
  int rawL = digitalRead(FLAME_LEFT);
  int rawC = digitalRead(FLAME_CENTER);
  int rawR = digitalRead(FLAME_RIGHT);
  long dist = getDistance();

  bool fireL = (rawL == HIGH);
  bool fireC = (rawC == HIGH);
  bool fireR = (rawR == HIGH);
  bool anyFire = fireL || fireC || fireR;

  // 2. Debug print every 500 ms
  static unsigned long lastPrint = 0;
  if (millis() - lastPrint > 500) {
    lastPrint = millis();
    Serial.print("L="); Serial.print(rawL);
    Serial.print(" C="); Serial.print(rawC);
    Serial.print(" R="); Serial.print(rawR);
    Serial.print(" Dist="); Serial.print(dist);
    Serial.print("cm Pump="); Serial.print(pumpActive ? "ON" : "OFF");
    Serial.print(" -> ");

    if (!anyFire) {
      Serial.println("NO FLAME (standby)");
    } else if (fireC && dist > 0 && dist <= STOP_DISTANCE) {
      Serial.println("CLOSE + FLAME -> SUPPRESS");
    } else if (fireC) {
      Serial.println("FLAME CENTER -> FORWARD");
    } else if (fireL) {
      Serial.println("FLAME LEFT -> TURN LEFT");
    } else if (fireR) {
      Serial.println("FLAME RIGHT -> TURN RIGHT");
    }
  }

  // 3. Action (fixed priority chain)
  if (!anyFire) {
    stopMotors();
    pumpOff();
  }
  else if (fireC && dist > 0 && dist <= STOP_DISTANCE) {
    stopMotors();
    pumpOn();
  }
  else if (fireC) {
    pumpOff();
    moveForward();
  }
  else if (fireL) {
    pumpOff();
    turnLeft();
  }
  else if (fireR) {
    pumpOff();
    turnRight();
  }

  delay(50);
}
