# Pet home pack, version 1

A pack adds furniture and themes to the pet home. It is a folder with a description and pictures. FrontEngine reads it and
never runs anything in it.

```text
pet-home-packs/
  sunny_corner/
    pack.json
    thumbnail.png
    furniture/
      warm_home/sun_chair.png
      night_studio/sun_chair.png
```

`pet-home-packs` is beside the settings; *Open the packs folder* on the Settings tab of the pet home opens it. Packs are read
when FrontEngine starts. A pack with a mistake is refused as a whole, and the same tab shows the reason.

## pack.json

```json
{
  "format": "frontengine.home-pack",
  "version": 1,
  "id": "sunny_corner",
  "name": "Sunny corner",
  "source": "https://example.com/sunny-corner",
  "license": "CC BY 4.0",
  "furniture": [
    {
      "id": "sun_chair",
      "name": "Sun chair",
      "category": "leisure",
      "width": 2,
      "solid": true,
      "points": [0],
      "activity": "relax",
      "effects": {"mood": 12},
      "poses": ["sit"],
      "price": 40,
      "comfort": 2
    }
  ],
  "themes": [
    {
      "id": "sunrise",
      "name": "Sunrise",
      "base": "warm_home",
      "floor": [214, 178, 140],
      "day": [255, 226, 196],
      "night": [52, 44, 78]
    }
  ]
}
```

Unknown fields are refused. `id` is the folder name: small letters, digits and `_`, up to 24 characters, starting with a
letter. `furniture` may be an empty list when there are themes.

### Furniture

| Field | Meaning |
| --- | --- |
| `id`, `name` | The id follows the same rule, up to 22 characters. The home calls the piece `<pack>__<id>` |
| `category` | `bed`, `table`, `workstation`, `leisure`, `decoration` or `bath` |
| `width` | How many cells it covers, 1 to 8 |
| `solid` | `true` when nothing else solid can stand in the same place |
| `activity` | What pets do there: `sleep`, `eat`, `work`, `play`, `relax` or `wash`. Leave it out for decoration |
| `points` | The cells where a pet stands while using it, counted from 0 at the left. Needed with an `activity` |
| `effects` | How much a need changes in a minute, from -60 to 60: `energy`, `fullness`, `mood`, `comfort`, `social`, `hygiene`. A place to sleep, eat or wash has to restore the need it is for |
| `poses` | What the pet should look like, best first: `sleep`, `feed`, `sit`, `play`, `greet`, `write`, `garden`, `craft`, `read`, `music`, `paint`, `watch`, `bathe`, `dress`, `idle` |
| `profession` | Only for a `workstation`: `writing`, `crafting`, `gardening` or `cooking` |
| `price`, `comfort` | 0 to 10000 coins, and 0 to 5. Selling returns half |
| `art` | The name of the picture, when it is not the id |

Only `id`, `name`, `category`, `width` and `solid` are required.

### Themes

`base` is the built-in theme whose furniture pictures are used: `warm_home`, `green_studio` or `night_studio`. `floor`, `day`
and `night` are colours as red, green and blue from 0 to 255.

## Pictures

- PNG, up to 2 MB each. The built-in ones are 96 pixels wide per cell, and the lower edge is the floor.
- `furniture/warm_home/<art>.png` is needed for every piece. The other themes are optional.
- `thumbnail.png` is the picture of the pack.

## Limits

64 pieces, 8 themes, 400 files, 64 KB for `pack.json`, 32 packs in all. Links, and files that could run (`.py`, `.exe`, `.js`,
`.html` and others), are refused.
