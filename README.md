# loop-preview

Turn the first three seconds into a 320-pixel-wide GIF.

Requires Python 3.9+ and FFmpeg on your PATH. No pip packages needed.

~~~sh
python loop_preview.py input.mp4 loop.gif
~~~

Choose a new output filename. Existing files are preserved.
The input must contain the required media track. Processing happens locally.

Released under the Zero-Clause BSD license.
