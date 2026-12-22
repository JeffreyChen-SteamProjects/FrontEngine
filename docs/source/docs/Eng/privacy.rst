Privacy
-------

FrontEngine works on your computer. There is no account, and nothing counts what you do. This page lists every time something leaves
your computer, and what is kept on it.

What can leave your computer
============================

* **A web page you open** is loaded like in any browser.
* **The weather** sends the place you typed to Open-Meteo.
* **Translating or asking about text on the screen** sends that text to Anthropic. If your computer cannot read the text itself,
  FrontEngine can send the picture of the area instead. Each needs its own consent, which you can take back in the window with the result.
* **Talking to the pet** sends what you write to Anthropic.
* **The phone remote** stays inside your own network.
* **Publishing to the Steam Workshop** uploads what you chose, and starts out private.

For Anthropic you need your own API key, in the environment variable ``ANTHROPIC_API_KEY``. FrontEngine reads it there and never saves it.
Without a key, none of this is sent.

What is kept on your computer
=============================

All of these are off until you turn them on, and all can be cleared.

* **Clipboard history** keeps text you copied, and forgets it when you close FrontEngine unless you ask it to stay.
  Clipboards often hold passwords, so think before you keep it.
* **Image clipboard history** does the same for pictures.
* **Capture history and search** keeps your region captures with the text in them, so that you can search for one later.
* **Screen time** adds up how long each program was in front.

The *Asset library* is a list of files you have added, with tags to find them by. It does not copy or delete the files. If you moved one,
*Relocate/repair* corrects your scenes and presets.

Sound
=====

Overlays, wallpapers and pets that move with sound read one number, the loudness. The audio spectrum looks at the sound itself, in memory.
Nothing is recorded.

While you share your screen
===========================

*Screen-sharing privacy* takes your overlays out of the picture others see while a meeting program is open. Add the names of the
programs you use; a meeting in a browser tab counts too. You still see everything yourself. This works on Windows.

It is there to keep the picture tidy. It does not stop a person who wants to look, or a camera pointed at your screen.
