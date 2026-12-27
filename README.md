# pico_oled_micropython

[Machina Speculatrix](https://medium.com/machina-speculatrix)

A simple library for driving 0.96in 128x64 SSD1306 OLED displays from Micropython on the Raspberry Pi Pico.

The library is deliberately simple because I only need to display text for debugging and information purposes and so have avoided graphics routines and optional fonts that would have just added bloat. But ultimately it's all based around a function that writes a single pixel on or off in a buffer, so adding other functions should be straightforward.

It includes a font that gives a text display of 21 characters by 8 lines in normal text mode and also provides a double-height/width option.

The class is based around a 1024-byte pixel buffer. All functions that 'write' to the display (either clearing or printing) actually just make changes to this buffer. You then have to call `show()` for the changes to appear on the screen.

Whenever you call one of the clear or print methods, the class sets a property (`_needs_update`) to True. You can test for this by interrogating the `needs.update` property function and, if it's True, call `show()`. The `show()` method resets `_needs_update` to False.

## Functions

Key methods are:

- `cmd(cmd_byte: int)`: Send a command to the display's I2C interface. Mostly used internally by the class, but might be handy for other purposes.
- `init_display()`: Sets up the display. It's called automatically upon instantiation and you probably won't need to call it yourself, but it's there.
- `clear()`: Clears the pixel buffer although it doesn't actually clear the display until you call `show()`.
- `show()`: Writes the pixel buffer to the display thereby displaying any changes you've made by calling clear or print functions.
- `clearln(line: int)`: Zeroes out one text line (ie, page) of the pixel buffer.
- `draw_pixel(x: int, y: int, turn_on: bool)`: Turns a single pixel on or off.
- `printstr_scaled(x: int, y: int, text: str, scale: int)`: This is the function that does all the work when printing text. It prints the supplied string at the X/Y coordinates given, with an option to use normal or double-size text (defaulting to the former).

The following methods are wrappers to `printstr_scaled()`:

- `printstr(x: int, y: int, text: str)`: Print normal-size text at the given X/Y coordinates.
- `printstr_double(x: int, y: int, text: str)`: Prints a double-size string at the given X/Y coordinates.
- `println(line: int, text: str)`: Prints a normal-size string at on the given line (0-7), starting at the left edge of the screen. Clears the line first to wipe out any existing text.
