#include "LiquidCrystal_I2C.h"
#include <Servo.h>

LiquidCrystal_I2C lcd(0x27,20,4);
Servo myServo;

void setup() {
  Serial.setRx(PB7);
  Serial.setTx(PB6);
  Serial.begin(9600);
  Serial.println("Program basladi");

  myServo.attach(D9);

  lcd.init();
  lcd.backlight();
  lcd.clear();
  lcd.setCursor(0,0);
  lcd.print("Servo Aci ");
}

void loop() {
  int pot_deger = analogRead(A0);
  int aci = map(pot_deger,0,1023,0,180);

  myServo.write(aci);

  lcd.setCursor(5,2);
  lcd.print(aci);
  lcd.print("   ");

  delay(50);
}
