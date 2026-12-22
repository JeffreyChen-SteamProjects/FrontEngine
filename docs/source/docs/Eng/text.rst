Text
----

.. image:: ../image/text/text.png

Puts text over everything else: a note to yourself, a clock, the weather, a countdown.

1. Choose what to *Show*. For *Text I type*, type it and press ``Enter``.
2. Set the size, font and colour. Turn on the outline to keep the text readable on any background.
3. Choose its position, or turn on *Scroll across the screen*.
4. Press *Close* when you are done.

The text on screen changes while you type and adjust.

What it can show
================

* *Text I type* - exactly what you type.
* *Clock* and *Date* - type a format such as ``%H:%M`` or ``%d.%m.%Y``, or leave it empty.
* *Countdown* - type minutes, a time such as ``18:30``, or a full date.
* *Stopwatch* - counts up from the moment you start it.
* *System stats* - for example ``CPU {cpu}%``. The page lists the fields you can use.
* *Weather* - type the city. The page lists the fields you can use.
* *Local TXT / JSON / CSV* - a file on this computer, read again as often as you set.

Text from a file
================

* A ``.txt`` file is shown whole.
* For a ``.json`` file, name the field by its path, such as ``/build/tasks``.
* For a ``.csv`` file, name the column by its heading.

The file is read again every 1 to 3600 seconds, so another program can keep the text up to date. It may be up to 1 MB.
The page says what is wrong if the file or the field is missing, and goes on by itself once it is fixed.
