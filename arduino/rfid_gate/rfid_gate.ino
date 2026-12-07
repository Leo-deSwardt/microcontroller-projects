// RFID access gate (Arduino Uno + MFRC522 reader)
//
// Scan a card. If its UID is on the allowed list, press button 1 within
// one second to open the gate (green LED / relay on pin 7). An unknown
// card or a missed button press flashes the red LED on pin 6.

#include <SPI.h>
#include <MFRC522.h>

#define SS_PIN 10
#define RST_PIN 9
#define RED_LED 6
#define GATE_PIN 7
#define BUTTON_1 8

// Put the UIDs of your own cards here (read them from the Serial Monitor)
const String ALLOWED_CARDS[] = {"AA BB CC DD", "11 22 33 44"};
const int NUM_ALLOWED = sizeof(ALLOWED_CARDS) / sizeof(ALLOWED_CARDS[0]);

MFRC522 mfrc522(SS_PIN, RST_PIN);

void setup() {
  Serial.begin(9600);
  SPI.begin();
  mfrc522.PCD_Init();
  Serial.println("Hold your card near the reader...");
  Serial.println();

  pinMode(RED_LED, OUTPUT);
  pinMode(GATE_PIN, OUTPUT);
  pinMode(BUTTON_1, INPUT);
  pinMode(2, INPUT);  // buttons 2 to 5 are wired for a longer code later
  pinMode(3, INPUT);
  pinMode(4, INPUT);
  pinMode(5, INPUT);
}

void flash(int pin) {
  digitalWrite(pin, HIGH);
  delay(1000);
  digitalWrite(pin, LOW);
}

bool isAllowed(String uid) {
  for (int i = 0; i < NUM_ALLOWED; i++) {
    if (uid == ALLOWED_CARDS[i]) return true;
  }
  return false;
}

void loop() {
  // Wait for a new card
  if (!mfrc522.PICC_IsNewCardPresent()) return;
  if (!mfrc522.PICC_ReadCardSerial()) return;

  // Build the UID as text, e.g. "AA BB CC DD"
  String content = "";
  for (byte i = 0; i < mfrc522.uid.size; i++) {
    content.concat(String(mfrc522.uid.uidByte[i] < 0x10 ? " 0" : " "));
    content.concat(String(mfrc522.uid.uidByte[i], HEX));
  }
  content.toUpperCase();
  String uid = content.substring(1);
  Serial.print("UID tag: ");
  Serial.println(uid);

  if (isAllowed(uid)) {
    Serial.println("Authorized tag. Press button 1...");
    delay(1000);
    if (digitalRead(BUTTON_1) == HIGH) {
      Serial.println("Correct, gate open");
      flash(GATE_PIN);
    } else {
      Serial.println("Wrong code");
      flash(RED_LED);
    }
  } else {
    Serial.println("Access denied");
    flash(RED_LED);
  }
}
