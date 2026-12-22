Tools
-----

.. image:: ../image/tools/tools.png

Small helpers for looking closely, capturing and recording. Each section on the page says what to do, and Esc leaves any of
them.

Measure
=======

* *Colour picker* copies the colour under the pointer, in the notation you choose.
* *Pixel ruler* gives the distance between two points, in real pixels.
* *Protractor* gives the angle between three points.

Click to measure, right-click to start again. The result is on the clipboard. Tick *Collect colors* to keep every colour
you pick, and open *Color palette* to name, group and export them for a web page.

Region capture
==============

*Capture area* lets you drag out an area. The picture goes to the clipboard. Then you can:

* pin it on top of everything with *Pin last*: drag it, scroll to resize it, double-click to close it
* mark it up with *Edit last capture*: crop, arrows, numbers, text, and black boxes over what nobody should see. What is under
  a black box is not in the picture you save.

Read text
=========

Copies the text out of a picture, a video or a window that will not let you select it. *Live OCR window* keeps reading the
same area and shows the newest text beside it.

Reading happens on your computer: with Windows itself, with macOS, or with Tesseract if you have installed it. Translating a
text and asking about it needs the internet; see :doc:`privacy`.

Record area
===========

Records an area as a GIF or an AVI video, without sound. Choose the format, the frames per second and the longest length,
drag out the area, and say where the file goes. You can pause, and the pause is not in the recording. A GIF can last up to two
minutes, a video up to an hour. *Include camera* puts your webcam in a corner.

Virtual camera
==============

Sends an area of the screen, overlays and all, as a webcam. Zoom, Teams or Discord can then choose it like any other camera.
You need the ``pyvirtualcam`` package and a virtual camera driver, such as the one that comes with OBS.

Camera
======

Shows your camera on the screen, round or square, mirrored if you like. Nothing is recorded or sent. Plugged one in just now?
Press *Refresh*.

Window layout
=============

* *Save layout* remembers where your windows are, and *Restore* puts them back.
* *Pin a window...* keeps the window of another program in front, and can make it see-through.
* *Replicate a window...* shows a small live copy of a window, or of a part of it. Good for watching a download or a chat
  while you work. Double-click the copy to close it.

Which of these work on macOS and Linux: :doc:`platforms`.
