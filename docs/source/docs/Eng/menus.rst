Presets and Settings
--------------------

Features menu

**Features**, the first menu, holds every tool grouped by purpose (media, scenes and wallpaper, widgets, focus and eye care, presenting, capture, pets, automation, content and Workshop, overlay control, settings and help), plus *Search features* (Ctrl+K), *Pinned* and *Recent*. Entries open the same pages and run the same commands as before, so hotkeys, presets, rules, the phone remote and MIDI keep working; the Presets, Settings, Language and Help menus appear inside it as they are. Sidebar groups fold with a click on their heading and stay folded. The tray menu gains *Open Pet home*. Every page has an icon in the sidebar; the search box at its top (Ctrl+K) opens Commands. The menu bar has four menus: Features, Presets, Settings (the interface language is the first entry) and Help (with the online documentation). On a wide window the setting pages keep their cards in one centred column; the pet home and the scene editor use the full width.

Presets menu

* Save preset... - remember everything the pages are set to, under a name.
* Load preset... - bring one back.
* Delete preset...
* Export preset... / Import preset... - move a preset between machines as a
  json file.
* Export package (+media) / Import package (+media) - the same, but with the
  images, videos and sounds it refers to, as a zip.
* Set as startup preset... - apply one automatically when FrontEngine starts.
* Import Workshop content... - install presets you subscribed to on Steam.

Settings menu

Every setting is also on the **Settings** page of the sidebar, just below the Control Center: the
same entries in the same groups - Appearance, Startup, Automation, Hotkeys and remote, Privacy and
data, Advanced - each with a line saying what it does and whether it is on. *All settings...* in the
menu opens it, and Commands (Ctrl+K) finds each setting by name. In the menu the groups are
submenus, with Language and Theme above them.

* Language - the first entry: seven languages, changed immediately; the current one is ticked.
* Hotkeys... - global shortcuts for hide all, show all, close all, mute all,
  opacity up and down, next dashboard page, lock, freeze the screen, the
  shortcut list, media play/pause, next and previous track, and moving the
  foreground window to the next monitor with its proportions kept.
* Theme - follow the system, light or dark. The window is layered glass over a blurred copy of the desktop wallpaper, or a built-in picture when *Background from the desktop wallpaper* in the same menu is off; the pet pages and their dialogs use a warm tint and the rounded jf open huninn typeface (Simplified Chinese keeps the system font).
* Scheduled day/night theme - a light theme by day and a dark one at night.
* Start with the system - launch FrontEngine at login.
* Restore last session - every page keeps the settings you left it with; overlays are not started again.
* Load plugins (advanced) - plugins are Python and run with the same rights as
  FrontEngine, so only install ones you trust.
* Smart pause... - hide the overlays while a fullscreen application is running,
  while on battery, or while named applications have focus.
* Keep the screen awake - stop the display sleeping while you have something on
  screen. It is released when you switch it off and when FrontEngine closes, so
  the machine goes back to its own power settings.
* App profiles... - apply a preset automatically when a given application comes
  to the front.
* Reminders... - a message every so many minutes, or at a time of day.
* Rules... - "when these conditions hold, do this". Combine a weekday, a time
  window, and which application has focus, then apply a preset, hide, show or
  close the overlays, or set the quality. A blank condition means "any", and a
  rule runs once when its conditions start holding rather than repeatedly while
  they do.
* Screensaver... - after so many minutes with no mouse or keyboard, put a
  chosen page's overlay on screen; moving the mouse takes it away again. It
  uses that page as you have it set up, and closes only what it opened, so
  anything you left running is still there when you come back.
* Scheduled preset... - apply a preset at a time of day, on the days you choose.
  With no day ticked it runs every day. It fires as the time passes, so starting
  FrontEngine later does not apply it late.
* Signage mode... - rotate through a list of presets on a timer, for a machine
  left running as a display. The main window can go to the tray while it runs -
  but only when there is a tray to bring it back from.
* Phone control: Settings → Remote control serves HTTPS only, with a token that changes on every start and a fixed action list. The local self-signed certificate is not automatically trusted by a phone. Export the public certificate and compare the displayed SHA-256 fingerprint before importing or trusting it through your phone/browser settings. The private key stays in the user data directory. Changed IP addresses, expiry or regeneration may require trusting a new certificate. TLS startup failure does not fall back to HTTP.
* Screen-sharing privacy... - hide the overlays from a screen capture while a
  meeting application is open. Matched against window titles, so a meeting held
  in a browser tab is caught too. Windows only.
* Screen time... - how long you spend in each application. Kept on this machine
  and never sent anywhere.
* Clipboard history... - what you copied recently, searchable, with pinning.
  Kept in memory unless you ask for it to persist, because clipboards often
  hold passwords.
* Export settings... / Import settings...

Help menu

* **How to use...** - a short guide inside the application: your first
  overlay, the settings every page shares, and how to clear the screen again.
* **Shortcut list...** - the global shortcuts as they are actually bound, shown
  over the screen. Rebinding them changes this list too. Press the shortcut for it
  again, or Escape, to put it away.
* **Online documentation** - opens these pages in a browser.
* Open issue tracker, and a reminder that F12 closes FrontEngine at once.

Plugins: enabling loading does not authorize a plugin. A plugin.json or single-file sidecar declares version, identity, entrypoint and capabilities; approval is checked before Python import and tied to the content digest. Changed code or declarations require approval again; legacy plugins require explicit full trust. Settings → Revoke plugin grants removes stored approvals; restart to unload already running code. Python plugins still run with full application privileges: declarations and consent are not an OS sandbox.

Rendering: Settings → Overlay rendering selects Auto, GPU or Software and shows the backend actually used. The GPU compositor uses OpenGL textures, shaders and framebuffers for layer order, transforms, opacity and clipping; initialization failure falls back to software with a reason. Existing QPainter content can still be rasterized on the CPU before texture upload; web/video/native widgets may use separate windows. Capture or recording may read a GPU frame back to the CPU. These paths are not a promise of zero-copy capture or measured speed gains. Scene GPU composition currently covers IMAGE, GIF and TEXT; puppet rendering uses its own Rigora window. Overlay redraws queue compositor updates until the parent window finishes painting, including when switching backends or monitors. Auto paints see-through overlays with ordinary Qt painting: their content is rasterized on the CPU either way, and on some graphics drivers the transparent area of a GPU-composited window turned black, blacking out the screen. Only GPU, or an opaque chroma-key background, uses the GPU compositor there; eye care, the focus dimmer, the presenting layers (keystrokes, cursor effects, drawing) and the whiteboard always paint with Qt. Particles and desktop 3D scenes check that their OpenGL surface keeps transparency: if it does not, particles stop and the Particle page says why, and a 3D scene does not start and reports the reason.

:doc:`runtime_interoperability`

Settings → macOS permissions and capabilities lists each feature as available, unavailable or unsupported and shows the permission or installation reason.

Open Commands from the search box at the top of the sidebar, or press Ctrl+K / Ctrl+Shift+P inside FrontEngine. Search the current interface language, English labels or stable command names; Up/Down selects and Enter runs. Commands include page navigation, capture, notes, the screen filter, Workshop and existing global actions. Preset/quality actions accept a value. Favorites and the last 20 commands survive restart; arguments and search text are not saved.

Plugin names do not replace built-in page entries.

Loaded plugin pages also appear in command search. Opening a result returns to the existing page and preserves its current input.

An exact name in the current interface language appears before favorites and recent commands. Changing the search selects its best match; updating favorites or the interface language without changing the query keeps the selected command and its argument.

Settings use grouped cards: common actions stay visible, and secondary commands move into More actions menus. Advanced tools and messages expand with Show details. The scene editor places the canvas beside Properties, Preview and Animation tabs. Fields and inline controls wrap in narrow windows; the bottom action remains visible. Commands show favorite state and keyboard hints. A failed command keeps its input for retry; selecting a different command clears the previous argument.

Presets → Preset versions keeps up to 50 distinct settings snapshots per preset across restarts. Saving records the previous and new configurations; identical settings are deduplicated. Select a version to compare field changes with the current page settings. Preview applies that exact configuration to page controls; Cancel preview, Escape or closing restores the original settings. Restore version applies and saves it, rolling page settings back if application or saving fails. Snapshots contain media paths, not copies of media files; preview does not open overlays. Existing JSON/ZIP presets remain compatible. History lives under presets/.versions; deleting a preset leaves its history available if the name is reused.

Settings → Rules adds priority (-1000…1000), cooldown (0…86400 whole seconds), condition preview and session execution history. Triggered rules execute from lower to higher priority, keeping table order for ties; higher priorities run last. Cooldown uses a monotonic clock: a blocked rising edge is consumed, and expiry does not execute while conditions remain true. Preview inspects unsaved rows without running actions or consuming edges. The last 200 receipts retain rule conditions, sampled context and dispatched/executed/failed/cooldown outcomes; history stays in memory. Invalid named rows prevent saving. Up to 200 rules are supported, with stable independent identities even for duplicate labels. Existing non-table conditions survive edits. An action callback reporting failure is recorded as failed, and one failure does not stop later rules.

Rules can load, play or stop a scene and show, hide, move or change the opacity of a named layer. Select the row and use Choose scene / layer target to browse JSON, .fescene or .puppet files, choose the primary/all/indexed screen, or select an editor layer. Playing with an empty path uses the current editor scene. File reads run in the background; a failed candidate leaves existing playback intact. The latest scene request replaces earlier pending requests; subsequent layer actions wait for it and fail if it fails. Locked or missing layers are rejected. Layer edits support undo and update playback; opacity is 0–100 and positions are limited to ±100000. Stop cancels pending requests and closes playback, keeping editor assets until replacement or application shutdown. Execution history records actual asynchronous completion. Scene actions also appear in the command palette: use a path or {"path":"scene.fescene","screen":"primary"}, a layer key for show/hide, {"layer":"title","opacity":50}, or {"layer":"title","x":20,"y":30}.

Settings → Image clipboard history is separately opt-in and off by default; opening it neither enables monitoring nor reads the clipboard. Apply settings enables recording and optional between-session local SQLite persistence. Choose 10–200 images and 8–128 MiB of PNG payloads; favorites protect from eviction while counting toward both limits, and a full favorite set rejects new images explicitly. Images are limited to 16 megapixels/eight MiB encoded each. One worker owns compression, thumbnails and database writes, with one latest pending clipboard image and coalesced result mailboxes; slow compression drops intermediate images. Thumbnails support favorite/delete/clear, copying the original image, desktop pinning and an in-memory reference board. Clear includes favorites and frees stored payload pages; turning persistence off deletes the local database while retaining current memory history. The database is clipboard-images.sqlite3 beside settings (132 MiB database bound, transient SQLite journals may add disk usage); no uploads or automatic OCR. Shutdown disconnects monitoring and requests asynchronous worker cleanup.

Settings → Capture history and search is separately opt-in. Opening does not save or recognize anything. Only explicit Tools region captures enter its local OCR worker, never clipboard monitoring or cloud fallback. Successful OCR becomes a case-insensitive text index; failures still save the image and show a reason tooltip. Date search uses exact YYYY-MM-DD in the user’s local timezone; leave fields empty for all entries. Copy, pin, reference board, favorites and deletion reuse image history controls. Optional capture-history.sqlite3 beside settings persists 10–200 captures / 8–128 MiB PNG data (16 MP/eight MiB per image; main database at most 132 MiB plus temporary journals). Delete removes OCR text together; clear includes favorites; persistence opt-out deletes the database. One latest pending capture skips intermediate inputs when slow; closing drops pending work/results without waiting for an active local recognizer.

Settings → Asset library registers selected images/GIFs, .puppet textures and JSON/.fescene scenes, with static thumbnails, comma-separated tags, case-insensitive name/path/tag search and favorites. It does not copy, delete or execute media; forgetting only removes catalog metadata. asset-library.json beside settings holds 200 entries/one MiB, 32 tags of 40 characters each; images at most 64 MiB/16 MP, archives 256 MiB and scenes 256 layers. Scene thumbnails combine image/text and labelled media placeholders; Puppet thumbnail is its first texture. Show references scans the current scene, active local presets and registered scene JSON (200 presets/16 MiB total); missing paths remain discoverable. Relocate validates the same resource type, shows exact references for confirmation, updates the current scene as an undoable edit and repairs writable workspace scene JSON/presets plus catalog. Literal text, immutable preset history, portable archives, external scene files and managed Workshop sources remain unchanged/read-only; imported local copies can be registered. Concurrent changes abort rather than overwrite. Up to 50 files/16 MiB are protected by an atomic rollback journal (.asset-relink.json); interruption recovers before the next job, unexpected edits retain the journal with an explicit conflict. An OS-owned .asset-library.lock prevents another app instance from recovering an active repair. Lazy serialized workers decode/scan/write off the GUI; shutdown cancels pending repair writes and restores an unchanged in-flight scene edit, discarding late results. Restart playback after changing a media path.

Help → Platform capabilities shows read-only adapter prerequisites and precise latest failures without starting capture/listeners. Linux audio uses distro pulseaudio-utils (parec) with PulseAudio or PipeWire Pulse compatibility: default output monitor for spectrum/reactivity, default microphone for lip sync. Unlike the Windows peak-only meter, Linux meter/reactivity reads actual audio samples; lazy first enabled sample starts one owned worker/child, keeps only 2048 sanitized float samples in memory, drops stale data and never writes/sends audio. Stop/close/app shutdown reaps only owned capture children without GUI joins. Device/server/permission failures are explicit. Linux foreign-window geometry/layout/topmost/monitor movement uses python-xlib (installed on Linux), EWMH and physical XRandR work areas; opacity requires a compositing manager. X11 pynput supports desktop input with DISPLAY/server access. Native Wayland arbitrary-window positioning and desktop-wide pynput input are unavailable, even with Xwayland; the UI gives this reason and monitor restoration refuses unsupported movement. Other native Wayland applications are never described as globally monitored. Linux protocol acceptance uses an isolated X11/Wayland server and virtual Pulse devices; physical Linux audio/multi-monitor and macOS hardware acceptance remain pending.

A meter stops its owned capture within 1.25 seconds after reactive sampling ends; a new enabled sample can restart it.

Closing remote-control settings while choosing a public-certificate export path discards the destination. That export creates no certificate or output file and does not overwrite an existing file. Cancelling only the file picker allows another attempt in the open settings dialog.

In Rules, Tab moves from the table to the other controls; arrow keys move between cells. Closing a scene action editor during file selection discards the returned path. Closing Rules while its target editor is open prevents the returned target from changing the rule. Cancelling either picker preserves the previous value, and you can reopen it to try again. Confirming a target changes the draft; confirm Rules to save it.

In the screen-text result editor and the signage preset list, Tab moves to the next control and Shift+Tab moves back without changing the text. Enter still inserts a new line. You can reach Copy or the rotation interval, then close or cancel with the keyboard. Cancelling signage leaves its saved settings unchanged.

If saving signage settings fails, the dialog shows the error and keeps your edits. The previous settings remain active. Correct the problem and confirm again to retry, or cancel to discard your edits.

The signage preset list and rotation interval expose their visible labels as accessibility names. These names follow language changes without altering your settings.

Scheduled presets show separate Hour and Minute labels. The preset, hour, minute, screensaver idle duration and source fields expose their visible labels as accessibility names, which follow language changes without changing the selected values.

If saving the screensaver or scheduled preset settings fails, the dialog shows the error and keeps your choices. The previous settings remain active. Correct the problem and confirm again to retry, or cancel to discard your changes. The screensaver source names also follow language changes without changing the selected source.

A damaged user_setting.json no longer keeps FrontEngine from starting: it runs on the defaults and keeps the old file beside it as user_setting.damaged-<time>.json. Exported settings leave out clipboard history, and imported notes, desktop pets and window position survive the restart they ask for. Imported presets never replace one of yours: the import gets a number. Preset names may use any language.

Preset packages carry only the media a page actually chose: the video, image, GIF and sound files, the particle image, the pet's image, script and sound, and a web page that opens a local file. Text, labels and every other field stay exactly as written, even when they name a file. A package stays within 4,096 files and 256 MiB so that it can be imported again; a larger export is refused and a file already at the destination is left as it was. Loading a preset whose media field is empty clears that page's file. The screensaver also starts from an image page that has only a slideshow folder with pictures in it. Meeting detection never lifts a Hide from capture you switched on yourself, and its toast says when some or all overlays could not be hidden. Turning off clipboard recording or screen time stops collecting at once; if the choice cannot be saved, a toast says the next launch may still use the old setting.
