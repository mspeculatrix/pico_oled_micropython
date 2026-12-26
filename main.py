from machine import I2C, Pin
from micropython import const

from ssd1306 import SSD1306

try:
	from typing import TYPE_CHECKING
except ImportError:
	TYPE_CHECKING = False
if TYPE_CHECKING:
	pass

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
update_display: bool = False


def main() -> None:
	global update_display

	display.clear()
	display.printstr_double(0, 0, 'Alive!')
	display.show()

	while True:
		if update_display:
			display.show()
			update_display = False
