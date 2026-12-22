Scene
-----

.. image:: ../image/scene/scene.png

A scene puts several things together, a video with a clock and a picture in the corner, say, and saves them as one file.

Make a scene
============

1. Open *Visual editor* and add something under *Add layer*. Or start from *Scene templates*, on the
   *Scene script* tab.
2. Drag it into place. Pull the lower right corner to change its size. The panel beside the canvas has exact numbers.
3. Press *Start scene* to put the scene on the desktop, and *Stop scene* to take it away.
4. Press *Save scene file...* to keep it.

Under *Edit* you can undo, copy and remove. ``Ctrl+Z`` and ``Ctrl+Y`` work too. Videos, web pages and pets are
still in the editor until you tick *Enable live previews*; they stay silent there.

Save as ``.fescene`` to take the scene to another computer: its pictures, videos and models go with it. A ``.json`` file only
remembers where they are.

Make it move
============

In *Animation timeline*, choose a time, move the layer or change its opacity, and add a keyframe. FrontEngine fills in what
happens between two of them. *Fade in* and *Slide in* are ready to use.

Work in 3D
==========

Switch the box above the canvas from 2D to 3D. You can then add models (GLB, glTF or OBJ), simple shapes, lights and a camera.
Pictures, videos and web pages can stand in the room too.

* **Move an object**: click it, then drag one of its coloured arrows. Choose turning or scaling in the toolbar.
* **Look around**: drag with the right button, move sideways with the middle one, and come closer with the wheel.
* **Choose what the audience sees**: *Use view as camera*.

3D needs a graphics card with OpenGL 3.3. Shadows and compressed models are not supported.

Send it to a video call
=======================

*Independent scene output* shows the scene in a window of its own, at a fixed size, and can send it as a webcam. It is silent, and it
does not matter what else is on your screen. You need the same driver as for the virtual camera in :doc:`tools`.

:doc:`Rules <presets>` can start, stop and change a scene by themselves.
