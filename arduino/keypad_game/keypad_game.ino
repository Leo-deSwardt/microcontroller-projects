// Number guessing game (Arduino Uno + 4x4 keypad + 16x2 LCD)
//
// Press A to pick a new secret number from 1 to 9, then guess it on the
// keypad. The LCD shows "Winner Winner!" or "Wrong!".

#include <LiquidCrystal.h>
#include <Keypad.h>

// ===== LCD setup =====
LiquidCrystal lcd(8, 9, 10, 11, 12, 13); // RS, E, D4, D5, D6, D7

// ===== Keypad setup =====
const byte ROWS = 4;
const byte COLS = 4;

char keys[ROWS][COLS] = {
  {'1','2','3','A'},
  {'4','5','6','B'},
  {'7','8','9','C'},
  {'*','0','#','D'}
};

byte rowPins[ROWS] = {7, 6, 5, 4};        // Row pins
byte colPins[COLS] = {A3, A2, A1, A0};    // Column pins

Keypad keypad = Keypad(makeKeymap(keys), rowPins, colPins, ROWS, COLS);

// ===== Variables =====
String prompt = "Enter guess:";
char secret = '1';

void setup() {
  randomSeed(analogRead(A5));  // unconnected pin gives a random seed
  secret = '0' + random(1, 10);
  lcd.begin(16, 2);
  lcd.clear();
  lcd.print(prompt);
}

void showMessage(const char* text, int ms) {
  lcd.clear();
  lcd.print(text);
  delay(ms);
  lcd.clear();
  lcd.print(prompt);
}

void loop() {
  char key = keypad.getKey();
  if (!key) return;

  // Show the pressed key on the second line
  lcd.setCursor(0, 1);
  lcd.print("                ");
  lcd.setCursor(0, 1);
  lcd.print(key);
  delay(500);

  if (key == 'A') {
    // Store the digit as a character ('1' to '9') so it can be compared
    // with the keypad key
    secret = '0' + random(1, 10);
    showMessage("New number set", 1000);
    return;
  }

  if (key == secret) {
    showMessage("Winner Winner!", 3000);
  } else {
    showMessage("Wrong!", 2000);
  }
}
