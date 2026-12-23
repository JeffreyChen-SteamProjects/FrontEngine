Workshop, packs and plugins
---------------------------

You can add things other people made: scenes, presets, furniture and themes for the pet home, and plugins.

Steam Workshop
==============

This needs the Steam version of FrontEngine and a running Steam.

1. Choose *Manage Workshop* in the *Presets* menu, then *Connect Steam*.
2. What you subscribed to on Steam is under *Subscriptions*. Select an entry and press *Load / import selected*.
3. Start it from its page. Furniture and themes are in the pet home after the next start of FrontEngine.

If you changed something you downloaded and a new version arrives, FrontEngine asks which one to keep.

To share something of your own, fill in *Publish / update* in the same window: the file, a preview picture under 1 MB, a title.
It starts out private, so you can look at it on Steam first.

Shared items hold pictures, videos, sounds, models and settings. FrontEngine refuses an item with a program or a web page file in it;
web addresses are fine. Paths to files on your computer are left out when you publish.

Without Steam, *Import Workshop content* reads a folder you already have.

Furniture packs
===============

Press *Open the packs folder* on the *Settings* tab of the :doc:`pet_home`, and put the pack's folder there. Its pieces
are in the shop after the next start. If a pack is broken, the same tab says why. If you remove a pack, its pieces wait in your save until it is
back.

A pack holds pictures and a description, and can never run anything. `How to make one <https://github.com/JeffreyChen-SteamProjects/FrontEngine/blob/main/docs/formats/home-pack-v1.md>`_.

Plugins
=======

A plugin is a program. It can do everything FrontEngine can do, so only use plugins from people you trust.

1. Put it into the ``plugins`` folder beside your settings.
2. Turn on *Load plugins (advanced)* and start FrontEngine again.
3. FrontEngine shows what the plugin says it needs, and asks whether to load it. It asks again whenever the plugin's code changes.

*Revoke plugin grants* takes all permissions back. `How to write one <https://github.com/JeffreyChen-SteamProjects/FrontEngine/blob/main/docs/development.md#plugins>`_.
