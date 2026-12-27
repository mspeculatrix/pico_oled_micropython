import time

from machine import I2C, Pin
from micropython import const

from ssd1306 import SSD1306

try:
	from typing import TYPE_CHECKING
except ImportError:
	TYPE_CHECKING = False
if TYPE_CHECKING:
	pass

# These values work for my setup. Modify to suit your own, if necessary.
SSD1306_I2C_ADDR: int = const(0x3C)
OLED_I2C_PORT: int = const(0)
OLED_I2C_SDA: Pin = Pin(20)
OLED_I2C_SCL: Pin = Pin(21)
OLED_I2C_FREQ: int = const(400000)

oled_i2c = I2C(
	OLED_I2C_PORT,
	scl=OLED_I2C_SCL,
	sda=OLED_I2C_SDA,
	freq=OLED_I2C_FREQ,
)
# Create display instance
display: SSD1306 = SSD1306(oled_i2c, SSD1306_I2C_ADDR)


def show_count(num: int) -> None:
	"""
	Just a silly example function that uses display functions so
	that, once called, the screen will need updating.
	"""
	display.clearln(0)
	display.clearln(1)
	display.printstr_double(0, 0, f'Count: {num}')


def main() -> None:
	display.clear()
	display.printstr_double(0, 0, 'SSD1306')
	display.println(2, 'I2C OLED 128 x 64')
	display.println(3, 'Raspberry Pi Pico')
	display.println(4, 'MicroPython')
	display.println(5, 'Machina Speculatrix')
	display.println(6, 'on Medium')
	# The following line is too long, but this shows how it simply
	# gets truncated without issues.
	display.println(7, '0123456789012345678901234567890')
	display.show()
	time.sleep(10)

	count: int = 0
	interval: int = 10

	while True:
		if count < 8:
			display.println(count, f'PAGE {count}')

		count += 1

		if count % interval == 0:
			# Do this only every 10 times through the loop to illustrate that
			# we're not calling display.show() every time
			show_count(count)

		if display.needs_update:
			print('updating display')
			display.show()

		time.sleep(1)


main()
