// 2D Heat Distribution Simulation for ESP32-S3 with ILI9341 Display (Rectangular Grid)

#include <Adafruit_GFX.h>
#include <Adafruit_ILI9341.h>
#include <SPI.h>

#define TFT_CS   5
#define TFT_DC   2
#define TFT_RST  4
#define TFT_MOSI 6
#define TFT_SCLK 7

Adafruit_ILI9341 tft = Adafruit_ILI9341(TFT_CS, TFT_DC, TFT_RST);

const int gridSize = 20;
float T[gridSize][gridSize];
float T_new[gridSize][gridSize];
const float alpha = 0.01;
const float dt = 0.1;
const float dx = 1.0;

const int cellSize = 10;
const int offsetX = 10;
const int offsetY = 30;

void setup() {
  Serial.begin(115200);
  SPI.begin(TFT_SCLK, -1, TFT_MOSI);
  tft.begin();
  tft.setRotation(1);
  tft.fillScreen(ILI9341_BLACK);
  tft.setTextColor(ILI9341_WHITE);
  tft.setTextSize(1);
  tft.setCursor(10, 5);
  tft.println("2D Heat Flow");

  // Initialize temperature field: center hot spot
  for (int y = 0; y < gridSize; y++) {
    for (int x = 0; x < gridSize; x++) {
      float dist = sqrt(pow(x - gridSize/2, 2) + pow(y - gridSize/2, 2));
      T[y][x] = (dist < 5) ? 100.0 : 25.0;
    }
  }
}

void loop() {
  // Update temperature using finite difference
  for (int y = 1; y < gridSize - 1; y++) {
    for (int x = 1; x < gridSize - 1; x++) {
      float d2x = (T[y][x+1] - 2*T[y][x] + T[y][x-1]) / (dx*dx);
      float d2y = (T[y+1][x] - 2*T[y][x] + T[y-1][x]) / (dx*dx);
      T_new[y][x] = T[y][x] + alpha * dt * (d2x + d2y);
    }
  }

  // Copy new values back
  for (int y = 1; y < gridSize - 1; y++) {
    for (int x = 1; x < gridSize - 1; x++) {
      T[y][x] = T_new[y][x];
    }
  }

  // Draw grid with gradient heat color
  for (int y = 0; y < gridSize; y++) {
    for (int x = 0; x < gridSize; x++) {
      uint16_t color = getHeatColor(T[y][x]);
      tft.fillRect(offsetX + x * cellSize, offsetY + y * cellSize, cellSize, cellSize, color);
    }
  }

  delay(100);
}

// Gradient colormap: blue (cold) to red (hot)
uint16_t getHeatColor(float temp) {
  float norm = constrain((temp - 25.0) / 75.0, 0.0, 1.0);
  uint8_t r = 255 * norm;
  uint8_t g = 255 * (1.0 - abs(norm - 0.5) * 2);  // green peaks at mid-temp
  uint8_t b = 255 * (1.0 - norm);
  return tft.color565(r, g, b);
}

