# ☮ Seasonal Peace Sign 🕊 

A Micropython project for creating a peace sign out of addressable, outdoor, color Fairy Lights.

In order to create unique lighting patterns, the code breaks the lights into segments of the 
peace sign:

* NW: the northwest arc of the outer circle
* NE: the northeast arc of the outer circle
* SE: the southeast arc of the outer circle
* SW: the southwest arc of the outer circle
* CEN: the vertical line through the center of the peace sign
* CEN_TOP: the top half of CEN
* CEN_BOT: the bottom half of CEN
* LLEG: the left, angled leg of the inner peace sign
* RLEG: the right, angled leg of the inner peace sign.

## 🔩 Materials

The peace sign is constructed from a hula hoop, a 12V strand of WS2811 LEDS and controlled by a 
Raspberry Pi Pico. For simplicity, the Pico is only wired to the data and ground lines of the 
light strip.

* [38" OD hula hoop](https://www.dancehoops.com/shop/p/naturalhdpe)
* [Seed Pixel String Lights](https://www.aliexpress.us/item/3256813304092130.html)
* [Raspberry Pi Pico 2](https://www.raspberrypi.com/products/raspberry-pi-pico-2/)


### 3' 2" Hoop measurements

|        | in  | cm     | pixels |
|----------------|-----|--------|-------|
| radius |  19 |  48.26 | 9     |
| diameter  |  38 |  96.52 | 19    |
| circumference  | 119 | 302.26 | 60    |
|        | 176 | 447.04  | 88    |

### ☮ Peach sign

|        | in  | cm     | pixels |
|----------------|-----|--------|-------|
| legs (2x) |  19 |  48.26 | 16*     |
| center line  |  38 |  96.52 | 19    |
| outer  | 119 | 302.26 | 60    |
| overlap | 7.5 | 19.05 | 8 |
|        | 183.5 | 466.09  | 105    |

* The legs are only 8 pixels because they skip the center line.

## 📝 Author

- [Tom Camp](https://github.com/Tom-Camp)

