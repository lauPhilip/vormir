# Vormir: architecture, feature map and roadmap

As of 2 January 2027. Vormir is a self-running village simulation that grows into a world of many peoples on a globe. ROADMAP.md is the path, lesson by lesson. This document is the reference beside it: how the code is divided, which libraries to use, where files go, and every agreed feature with what it depends on and the lesson that delivers it.

## Principles

Four rules hold the design together. The engine never prints, draws or knows about a window, which keeps it testable and lets a 3D globe view join the Pygame view later. The sim never computes which tiles are next to each other but asks the world, so a flat grid can become a wrapping map and then a sphere without touching the systems. Everything that happens becomes an event in a log, which gives the chronicle, save, replay and rewind from one mechanism. And nothing is scripted: stories appear when numbers cross thresholds, with every number kept in one tuning file and every run repeatable from one seed.

Six more rules were added on 1 January 2027. ROADMAP.md lists them too, together with the mechanics that were left out on purpose.

| Rule | What it means |
|---|---|
| A village you watch | A mechanic fits if the villagers do it by themselves, and does not fit if it needs someone to play |
| A Python desktop app | Vormir stays in Python and on the desktop. There is no browser, server or JavaScript |
| No language models inside Vormir | Every behaviour and every line of text comes from code and data written by hand. Methods trained on Vormir's own runs, such as Q-learning or a small neural net, are fine |
| Unpredictable to watch, repeatable to run | All randomness goes through the one seeded source, so behaviour can be hard to guess and still be tested |
| The map remembers what happened on it | Every action leaves a mark on the tiles: paths, stumps, poor soil, ruins, gravestones, burnt ground |
| A resource earns its place | Only add a resource if someone needs it and it is scarce somewhere |

## Architecture

The code has two halves and a strict direction between them. Views send commands into the engine and receive state and events back. The engine never calls a view.

```mermaid
flowchart TB
  subgraph VIEWS["Views: everything that draws"]
    PG["Pygame view<br/>world, sprites, HUD, input"]
    GLOBE["Globe view<br/>Python 3D library, hexagon sphere"]
  end
  subgraph ENGINE["Engine: pure Python, never draws"]
    TICK["Tick loop"]
    SYS["Systems, run in a fixed order"]
    WORLD["World<br/>tiles and neighbours"]
    ENT["Entities<br/>villagers, animals, buildings, settlements"]
    LOG["Event log"]
  end
  CFG["Config<br/>tuning, names, roles, regions, seed"]
  SAVE["Save, replay, chronicle"]
  PG -- commands --> TICK
  GLOBE -- commands --> TICK
  TICK --> SYS
  CFG --> SYS
  SYS --> WORLD
  SYS --> ENT
  SYS --> LOG
  LOG -- state and events --> PG
  LOG -- state and events --> GLOBE
  LOG --> SAVE
```

Inside the engine, one tick runs the systems in a fixed order. Each system reads and changes the world and the entities, and emits events. Keeping the order fixed is what makes a seeded run repeatable.

| Order | System | What it does each tick |
|---|---|---|
| 1 | Time | Advance the clock: hour, day, season, year |
| 2 | Nature | Weather, wind, temperature, moon, tides, rivers, ice, soil, regrowth, crop and tree stages, spoilage, pests, migrations, ecology |
| 3 | Needs | Hunger, thirst, energy and mood drift, sickness spreads |
| 4 | Decisions | Each villager scores options and picks a task |
| 5 | Movement | Pathfinding and one step along the path |
| 6 | Work | Harvest, carry, build, cook, craft, teach, research |
| 7 | Social | Bonds, gossip, courtship, helping, mentoring, crime |
| 8 | Economy | Sales, prices, wages, shared ventures, inheritance |
| 9 | Settlements | Membership, stages, planner, guilds, assembly, knowledge |
| 10 | Relations | Liking between settlements, alliances, jealousy, raids, news |
| 11 | Life cycle | Births, ageing, deaths, role choice at adulthood |
| 12 | Chronicle | Turn this tick's events into log lines, eras and bookmarks |

A system is small and does one job, so each can be written and tested on its own. Algorithms such as pathfinding and flood fill live in their own folder with no knowledge of villagers, which lets several systems share them.

## Libraries

The stack stays small on purpose. Most of the sim needs only Python itself, and each added library should solve a problem you have already met.

| When | Library | Used for | Notes |
|---|---|---|---|
| Now | pygame-ce | Window, drawing, input, sprites | Community edition of Pygame, installed as pygame-ce and imported as pygame. Latest release 2.5.8 (August 2026). The original pygame has had no release since 2.6.1 in September 2024 and has no builds for Python 3.14 or newer. Uninstall pygame before installing it, since the two cannot coexist. |
| Now | pytest | One test at a time | You already use it. Engine code with no drawing is easy to test. |
| Now | Python standard library | random, dataclasses, enum, json, pathlib, collections.deque, heapq | Covers seeded randomness, entity records, config files, search queues and A* priority queues without extra installs. |
| Engine split | ruff | Formatting and lint | Optional. One fast tool that keeps style consistent as the code grows. |
| Engine split | sqlite3 (standard library) | Event log and saves | A single file database, already part of Python. |
| World map | opensimplex or your own noise | Terrain and biomes | Writing value noise yourself is a good lesson. Use a library only if you want smoother terrain quickly. Check its current version when you get there. |
| World map | numpy | Large tile arrays | Optional and only if plain lists become slow. Do not add it before you measure a problem. |
| Any time | mypy or pyright | Type hints checked before running | Optional. Catches mistakes such as a tuple where two numbers were expected. |
| Lesson 6 | hypothesis | Property-based tests | Optional. Invents odd worlds and checks that the rules always hold. |
| Learning quests | scikit-learn | Decision trees, k-means, simple classifiers | Optional, and only for the learning quests in the roadmap's menu. Q-learning needs no library. |
| Globe stage | Panda3D, Ursina or raylib (pyray) | The 3D hexagon globe | A Python 3D library, so Vormir stays one desktop program. Pygame is 2D only, and Ursina is a simpler layer on top of Panda3D. Choose one and check its current version when you get there. |

Only the pygame-ce status was checked, on 22 December 2026. For the others, look up the current version when you reach that stage.

## Folder structure

Today the project is one folder, and it already follows the rule that matters: crops.py, world.py and farmer.py never import Pygame.

```text
village/
  crops.py        how one plant grows
  world.py        what exists and where, and what happens each tick
  farmer.py       who the farmer is and how he moves (Lesson 3)
  render.py       draws the world as text
  window.py       draws the world in Pygame
  main.py         runs the text version
  test_*.py       prove that each part works
```

The tree below is the target layout. Lesson 13 is where you move to it, and until then the files stay where they are.

```text
vormir/
  README.md
  HANDOVER.md
  ROADMAP.md
  VORMIR_DESIGN.md            this document
  pyproject.toml
  main.py                     starts the Pygame view
  config/
    tuning.json               every rate, price and threshold
    names.json                first names, bynames, place name parts
    roles.json                roles, what they need, what unlocks them
    regions.json              biomes, their rules and cloth colours
    advancements.json         the five knowledge tracks
    recipes.json              what is made from what, where, and with how much work
  assets/
    sprites/                  the unzipped sprite set
    maps/                     starting maps drawn with letters
  engine/                     pure Python, never imports pygame
    engine.py                 the tick: runs systems in order
    world.py                  tiles, neighbours, wrapping
    worldgen.py               noise, biomes, regions
    clock.py                  hours, days, seasons
    rng.py                    one seeded random source
    events.py                 event records and the log
    commands.py               what a view may ask the engine to do
    save.py                   save, load, replay
    entities/
      villager.py  animal.py  building.py  settlement.py  item.py  house.py
    systems/
      time_system.py  weather.py  sky.py  water.py  soil.py  wildlife.py
      growth.py  needs.py  decisions.py
      movement.py  work.py  social.py  family.py  economy.py
      settlements.py  law.py  knowledge.py  relations.py  threats.py
      chronicle.py
    algorithms/
      scoring.py              utility scoring
      pathfinding.py          breadth-first search and A*
      flood_fill.py           nearest resource, territory
      components.py           grouping houses into settlements
      spreading.py            sickness, gossip, fire, mood
      noise.py  voronoi.py    world generation
      namegen.py              names for people and places
      markov.py  edit_distance.py   weather, names, language
  view_pygame/                everything that draws
    app.py                    window and main loop
    camera.py  input.py
    sprites.py                loading, scaling, recolouring
    render_world.py  render_entities.py
    hud.py                    click panel, top bar, buttons
    family_tree.py  graphs.py
  view_globe/                 globe stage, a second view
    app.py                    3D window and main loop
    hexsphere.py              the sphere of hexagon tiles
    render_globe.py           draws tiles and entities on the sphere
  tools/
    replay.py  inspect_save.py
  tests/
    engine/                   mirrors the engine folders
    algorithms/
```

The rule that matters is the boundary: nothing under engine may import pygame, and nothing under view_pygame may change the world except by sending a command.

## Feature map

The map lists all 168 agreed features in 18 systems. 25 of them were added in the first days of January 2027 and sit at the end of their tables. Each row names what the feature depends on, the algorithm behind it where there is one, and the lesson that delivers it.

### World

| Feature | What it does | Depends on | Algorithm | Lesson |
|---|---|---|---|---|
| Tile grid | Flat tiles the sim runs on | - | Grid | 3 |
| Neighbours question | The sim asks the world for a tile's neighbours and never computes them | Tile grid | Adjacency | 6, 13 |
| Wrapping map and poles | East joins west, ice at top and bottom | Neighbours question | Modulo | 19, 20 |
| Biomes as domains | Forest, tundra, coast, steppe, marsh, mountain with own rules | World generation | Noise maps | 19, 20 |
| World generation | Terrain from a seed | Seeded randomness | Noise maps, Voronoi | 19, 20 |
| Caves | Dark biome with ore, crystals, mushrooms, warm in winter | Biomes | Flood fill for light | 19, 20 |
| Fog of the map | Unknown tiles hidden until scouted | Scout role | Flood fill | 19, 20 |
| Weather and disasters | Rain, snow, storms, drought, fire | Time | Spreading model | 19, 20 |
| Ecology | Overuse of forest, game and fish has consequences | Regrowth | Predator and prey | 19, 20 |
| Hexagon sphere | True globe drawn in 3D | Neighbours question | Subdivided icosahedron | 24 |
| Tile kinds | Each tile is grass, soil, water or rock, and crops grow only on soil | Tile grid | Set lookup | 5 |
| Places | The storehouse, a campfire and a home have positions that villagers walk to | Tile grid | - | 5 |
| Map from a text file | A file of letters builds the starting world | Tile kinds | Parsing | Side quest |
| Paths that wear in | Tiles walked over often become a path | Movement | Counters, thresholds | Side quest |
| Event deck | A shuffled, seeded pile of events such as a storm, a blight, a trader or a good year | Seeded randomness | Shuffled deck | 7, 19 |

### Time

| Feature | What it does | Depends on | Algorithm | Lesson |
|---|---|---|---|---|
| Day and night | Night triggers sleep | Clock | State machine | 5 to 7 |
| Seasons | Drive crops, winter pressure, festivals | Clock | State machine | 5 to 7 |
| Eras | Periods named by what defined them | Chronicle | Template grammar | 23 |
| World events | Comet, plague, decade without summer | Seasons | Seeded randomness | 24 |

### Resources

| Feature | What it does | Depends on | Algorithm | Lesson |
|---|---|---|---|---|
| Harvesting | Trees, rocks, bushes leave a depleted form and drop an item | Tile grid | State machine | 4, 8, 11 |
| Regrowth | Stump to sapling to tree, bushes refill, rocks run out | Harvesting | State machine | 4, 8, 11 |
| Carrying and stockpile | Goods are carried and stored | Harvesting | - | 4, 8, 11 |
| Food chain | Wheat to flour to bread, milk to cheese | Cook, water mill | State machine | 14, 15 |
| Spoilage | Raw food spoils, cooked and stored food keeps | Stockpile | Timers | 14, 15 |
| Stock of goods | One store holds food, wood, stone and more, and has a size | Carrying and stockpile | Dictionary | 8 |
| Tree planting | Villagers plant saplings when wood is short and trees are far away | Regrowth | Utility scoring | 8 |
| Firewood and warmth | Burned wood is gone, and cold is a need in winter met by fire, a house or warm clothes | Seasons | Timers | 7 |
| Wells and watering | A well lets a village away from the river drink, and watered soil grows crops faster | Stock of goods | - | 7, 8 |
| Recipes as data | One table says what is made from what, where, and with how much work | Food chain | Data table, goal planning | 17 |
| Crop calendar | Each crop has its own months for sowing and harvest, read from one table, so harvests spread over the year | Seasons | Data table | 7 |

### Buildings

| Feature | What it does | Depends on | Algorithm | Lesson |
|---|---|---|---|---|
| Build stages | Foundation, frame, finished as materials arrive | Carrying | State machine | 4, 8, 11 |
| Housing capacity | Villagers sleep in a house or by a fire | Build stages | - | 5 to 7 |
| Village planner | Decides what gets built next | Settlements | Utility scoring | 17, 18 |
| Comfort | Furniture and hearth make a home restore energy faster | Housing | - | 17, 18 |
| Barn-raising | Whole village speeds a big build | Bonds | - | 17, 18 |
| Great works | Lighthouse, great hall, stone circle over a generation | Knowledge, surplus | - | 23 |
| Ruins | Dead settlements leave ruins to scavenge | Settlements | - | 23 |
| Fences | Built only around a crop field or an animal pen, they cost wood and stop animals | Build stages | Edge detection | 11 |
| One at a time | A well, mill or anvil serves one villager at once, and the others wait or go elsewhere | Build stages | Resource locking | 9 |

### Villager

| Feature | What it does | Depends on | Algorithm | Lesson |
|---|---|---|---|---|
| Movement | Walks between tiles with direction sprites | Tile grid | Grid movement | 3 |
| Pathfinding | Walks around water and buildings | Movement | Breadth-first search, A* | 4, 8, 11 |
| Needs | Health, hunger, thirst, energy, mood | Time | Timers | Side quest |
| Task chooser | Scores options and picks the best | Needs | Utility scoring | 5 to 7 |
| Names and nicknames | Random name, bynames earned from deeds | - | Name generator | Side quest |
| Traits | Two or three traits tilt task scores | Task chooser | Weighted choice | 10, 16 |
| Memory | Remembers the last things done to them | Bonds | Queue | 10, 16 |
| Ambitions and fears | A life goal and a fear shape choices | Traits | Utility scoring | 10, 16 |
| Leisure | Free time keeps mood up | Mood | Utility scoring | 17, 18 |
| Ageing and death | Child, adult, elder, gravestone | Time | State machine | 10, 16 |
| Sickness | Spreads among close neighbours, worse in winter | Needs | Spreading model | 17, 18 |
| Personal limits | Each villager has his own hungry-at and tired-at numbers | Needs | - | 5, 6 |
| Whims and mistakes | Seeded noise in choices and results makes behaviour hard to guess and still repeatable | Task chooser | Weighted choice | 6 |

### Family

| Feature | What it does | Depends on | Algorithm | Lesson |
|---|---|---|---|---|
| Bonds | Liking score per pair of villagers | Villager | Graph | 10, 16 |
| Courtship and couples | Pairs form between villagers who like each other | Bonds | Weighted choice | 10, 16 |
| Children | Couples with house and food have a child | Couples, housing | - | 10, 16 |
| Heredity | Children inherit hair colour and traits | Children | Weighted choice | 10, 16 |
| Childhood play | Play sets first bonds | Children | - | 10, 16 |
| Inheritance | House and coins pass to children | Death, coins | - | 10, 16 |
| Mourning | Friends and family lose mood after a death | Bonds | - | 10, 16 |
| Family houses | Named bloodlines with crest, wealth and rivalries | Inheritance | Graph | 21, 22 |
| Family trees | View ancestors and descendants | Children | Tree | 10, 16 |
| Household land | A household claims its house and the land around it, more for a larger family, and nothing is drawn for it | Children, housing | Distance | 10 |

### Roles

| Feature | What it does | Depends on | Algorithm | Lesson |
|---|---|---|---|---|
| Roles and skill | Repeating a job makes a villager faster | Task chooser | - | 14, 15 |
| Camp roles | Farmer, woodcutter, builder | Roles | - | 14, 15 |
| Hamlet roles | Hunter, fisher, stonecutter, herder, cook | Settlement stages | - | 17, 18 |
| Village roles | Blacksmith, priest, trader, teacher, guard, healer | Settlement stages | - | 17, 18 |
| Town roles | Jarl, scholar, inventor, skald, scout, messenger | Settlement stages | - | 21, 22 |
| School and role choice | Schooled children can pick skilled roles | Teacher, children | Utility scoring | 17, 18 |
| Work crews | Frequent co-workers become a faster crew | Bonds | - | 14, 15 |
| Guilds and ranks | Same-role villagers band together, masters judge masterpieces | Roles | - | 14, 15 |
| Harvest gangs | Everyone drops their role at harvest | Seasons | - | 17, 18 |
| Mentoring | Skill passes between co-workers | Roles, bonds | - | 14, 15 |

### Economy

| Feature | What it does | Depends on | Algorithm | Lesson |
|---|---|---|---|---|
| Personal inventory and coins | Villagers own goods and money | Carrying | - | 14, 15 |
| Trade at fixed price | Surplus meets need at the market stall | Coins | Matching | 14, 15 |
| Moving prices | Scarce goods cost more | Trade | Supply and demand | 14, 15 |
| Haggling | Skill and bond decide the price | Trade, bonds | Scoring | 14, 15 |
| Shared ventures | Pool coins for a ship or workshop | Coins, bonds | - | 14, 15 |
| Animals and products | Sheep, pigs, chickens, cows give wool, eggs, milk | Herder | Timers | 14, 15 |
| Taming | Feeding a wild animal tames it | Animals | Counter | 14, 15 |
| Caravans and sea routes | Regular trade becomes a named route | Trade between settlements | Pathfinding | 21, 22 |
| Land sales and disputes | Land can be sold for coins, and claims that meet are judged by the assembly | Household land, coins | - | 15, 18 |

### Settlements

| Feature | What it does | Depends on | Algorithm | Lesson |
|---|---|---|---|---|
| Communities | Close houses form a settlement with shared stockpile and name | Housing | Connected components | 17, 18 |
| Stages | Camp, hamlet, village, town, jarldom | Communities | Thresholds | 17, 18 |
| Founding | Crowded settlements send founders out | Stages | Flood fill | 17, 18 |
| Territory and borders | Each tile belongs to the closest settlement | Communities | Multi-source flood fill | 19, 20 |
| Region colours | Cloth colour follows the region and changes on joining | Territory | Palette swap | 19, 20 |
| Ways of ruling and laws | Jarl, assembly or elders, and adopted rules | Stages | - | 23 |
| Customs | Settlements drift into their own habits | Time | Random drift | 21, 22 |

### Law

| Feature | What it does | Depends on | Algorithm | Lesson |
|---|---|---|---|---|
| Crime | Theft and brawls from need or grudges | Bonds, needs | Thresholds | 17, 18 |
| The assembly | Households judge a wrongdoer | Crime | Voting | 17, 18 |
| Outlaws | Exiles live in the wild, join clans or earn a way back | Assembly | - | 17, 18 |

### Social

| Feature | What it does | Depends on | Algorithm | Lesson |
|---|---|---|---|---|
| Gossip | News spreads from villager to villager | Bonds | Spreading model | 17, 18 |
| Friendship and rivalry | High and low liking change behaviour | Bonds | - | 10, 16 |
| Helping and reputation | Generous acts raise standing | Traits | Averages | 10, 16 |
| Feuds | Grudges pass to children | Family houses | - | 21, 22 |
| Mood spreading | Mood moves between neighbours | Mood | Spreading model | 17, 18 |
| Feasts and festivals | Harvest feasts lift mood and relations | Cook, priest | - | 17, 18 |
| Beliefs, omens and cults | Events read as omens, new beliefs spread | Priest | Spreading model | 21, 22 |
| Crafts, music, games | Carvings, songs, contests | Leisure | - | 17, 18 |
| Rescue and heroes | A rescue creates a hero and followers | Threats | - | 21, 22 |
| Legends and ancestors | Titles, rune stones, pride in history | Chronicle | - | 23 |

### Relations

| Feature | What it does | Depends on | Algorithm | Lesson |
|---|---|---|---|---|
| Settlement relations | One liking score per pair of settlements | Communities | Graph | 21, 22 |
| Alliances | Allies share food and defend each other | Relations | Thresholds | 21, 22 |
| Jealousy | A much richer neighbour sours relations | Relations, wealth | Scoring | 21, 22 |
| Messengers and news | News travels as fast as it is carried | Relations | Pathfinding | 21, 22 |
| Spies and rumours | Learn a rival's strength or spread false gossip | Gossip | - | 21, 22 |
| Hostages and wards | Children exchanged to keep a peace | Alliances | - | 21, 22 |
| Diplomacy | Treaties, tribute, marriage pacts | Alliances | - | 21, 22 |
| Migration | Hunger or war sends groups walking | Relations | Pathfinding | 21, 22 |
| Cultures drift apart | Isolated peoples diverge in customs and names | Customs | Random drift | 21, 22 |

### Threats

| Feature | What it does | Depends on | Algorithm | Lesson |
|---|---|---|---|---|
| Wolves and bears | Appear in winter or when forest shrinks | Ecology | Predator and prey | 19, 20 |
| Harsh winter | Tests stockpile and housing | Seasons | - | 5 to 7 |
| Raids | Fire when relations fall too low | Relations | Thresholds | 21, 22 |
| Guards and army | Protect the community | Roles, weapons | - | 21, 22 |
| Barbarian clans | Hunt and raid, can be fought, paid, traded with or joined | Caves, relations | - | 21, 22 |
| Hunting and raiding parties | Groups form around a leader | Bonds | - | 21, 22 |

### Knowledge

| Feature | What it does | Depends on | Algorithm | Lesson |
|---|---|---|---|---|
| Knowledge points | Scholars, teachers and inventors produce knowledge | School | Counters | 23 |
| Five tracks | Farming, craft, building, sea, learning | Knowledge points | Dependency graph | 23 |
| Library | Stores knowledge beyond living memory | Knowledge points | - | 23 |
| Inventor's experiments | Risky tries that can leap ahead | Workshop | Weighted choice | 23 |
| Spreading and loss | Advancements pass to allies and can be lost | Alliances, ruins | Spreading model | 23 |
| Ages | Stone, bronze, iron by highest craft advancement | Five tracks | - | 23 |
| Maps | Scout knowledge as an item to trade or copy | Fog, library | - | 19, 20 |
| Personal knowledge | Each villager knows specific things, and knowledge dies with its last holder unless taught or written | Roles | Sets | 23 |
| Teaching | One piece of knowledge passes from one villager to another and takes time | Personal knowledge | - | 23 |
| Books | An object that holds one piece of knowledge, which can be stored, traded, burnt or found, and needs literacy and its language to read | Library, writing | - | 23 |
| The scribe's chronicle | History is written by a villager who records only what he saw or was told | Chronicle | Template grammar | 23 |

### Interface

| Feature | What it does | Depends on | Algorithm | Lesson |
|---|---|---|---|---|
| Click panel | Name, task, bars, traits, partner, coins | Needs | Hit testing | Side quest |
| Speed controls and top bar | Pause, play, fast, resource totals | Clock | - | 5 to 7 |
| Follow mode | Camera stays on one villager | Camera | - | 23 |
| Bookmarks | Notable moments flagged to jump back to | Event log | - | 23 |
| Graphs and history view | Population, food, knowledge, wealth over time | Event log | - | 23 |
| God mode | Commands queue for the next tick | Commands | Queue | 24 |

### Language

| Feature | What it does | Depends on | Algorithm | Lesson |
|---|---|---|---|---|
| Invented words | Villagers coin a word for a thing when they first need to tell someone | Gossip | Name generator | 21, 22 |
| Shared vocabulary | Speaker and listener keep the word that worked, so a settlement converges on one | Invented words | Naming game | 21, 22 |
| Dialects and loanwords | Isolated settlements settle on different words, and trade mixes them | Shared vocabulary | Naming game | 21, 22 |
| Understanding | How many words two villagers share decides how well gossip, trade and haggling go | Dialects | Set overlap | 21, 22 |
| Interpreters | Traders and children of mixed marriages speak two dialects | Understanding | - | 21, 22 |
| Signals | Horn calls and beacon fires carry simple warnings over distance | Messengers | Flood fill | 21, 22 |
| Writing | The learning track turns words into glyphs on rune stones and in the library | Knowledge tracks | - | 23 |
| Names from the language | People and places are named from the settlement's own syllables | Shared vocabulary | Name generator | 21, 22 |
| Dictionary view | See a settlement's words and how they changed | Shared vocabulary | - | 23 |
| Sounds per region | Each region builds its words from its own small set of syllables | Invented words | Markov chain | 22 |
| Drift | Each generation learns the words slightly wrong, so a language splits over time | Shared vocabulary | Random drift | 22 |
| Language family tree | Which languages are related is worked out from the words alone | Dialects and loanwords | Edit distance, clustering | 22 |
| Messages | Every exchange has a topic, a subject and a place, and language decides how much arrives | Understanding | - | 16, 22 |

### Nature

| Feature | What it does | Depends on | Algorithm | Lesson |
|---|---|---|---|---|
| Wind | Daily direction and strength drive sails, windmills, fire spread and scent | Weather | Noise field | 19, 20 |
| Moon phases | Bright nights are safer, dark ones favour wolves and raiders | Day and night | Cycle counter | 19, 20 |
| Stars and northern lights | Clear nights help navigation, an aurora is a rare shared event | Day and night | Seeded randomness | 19, 20 |
| Day length | Long summer days, short winter days, more extreme near the poles | Seasons, wrapping map | Sine curve | 19, 20 |
| Rivers | Water flows from mountains to the sea, giving fresh water, fish and boat routes | World generation | Downhill flow | 19, 20 |
| Floods and thaw | Spring melt floods fields near the bank and leaves richer soil | Rivers, seasons | Flood fill | 19, 20 |
| Ice | Lakes and rivers freeze, closing boats and opening a road across | Temperature | State machine | 19, 20 |
| Tides | Low tide uncovers shellfish, high tide lets ships leave | Coast | Cycle counter | 19, 20 |
| Soil fertility | Fields wear out under one crop and recover when fallow | Crops | Counters | 19, 20 |
| Temperature | Warmth per tile from season, biome and height limits crops and needs fire or furs | Seasons, biomes | Formula | 19, 20 |
| Snow depth and mud | Deep snow and spring mud slow walking and isolate villages | Temperature | Movement cost | 19, 20 |
| Lightning | A strike can start a fire and is read as an omen | Weather | Seeded randomness | 19, 20 |
| Animal migrations | Herds, birds and fish runs arrive and leave with the seasons | Seasons | Pathfinding | 19, 20 |
| Pests and blight | Locusts or disease wipe out a field and spread to the next | Crops | Spreading model | 19, 20 |
| Bees and wild plants | Bees give honey and lift nearby harvests, wild plants have seasons | Seasons | Flood fill | 19, 20 |
| Rare shocks | An earthquake or volcano reshapes part of the map | World events | Seeded randomness | 24 |

### Engine

| Feature | What it does | Depends on | Algorithm | Lesson |
|---|---|---|---|---|
| Event log | Everything that happens is an event | - | Event log | 6, 13 |
| Seeded randomness | One seed makes a run repeatable | - | Seeded generator | 6, 13 |
| Tuning file | All numbers in one place | - | - | 6, 13 |
| Save, replay, rewind | Rebuild any moment from the log | Event log | Event sourcing | 6, 13 |
| Chronicle | Readable lines from events | Event log | Template grammar | 23 |
| Incursions and arena | New domains appear, champions fight in leagues | Globe stage | - | 24 |

## Lessons and systems

ROADMAP.md holds the lessons in full, with their tests and hints. The table shows which systems of the feature map each lesson touches, so you can look up the detail when you reach it.

| Lesson | You build | You learn | Systems in the feature map |
|---|---|---|---|
| 1 | Wheat that grows | Classes, state, testing | Resources |
| 2 | A world drawn as text | Dictionaries, nested loops | World |
| 2.5 | A Pygame window | Pixels, reusing a pattern | Interface |
| 3 | A farmer who walks | Coordinates, if and elif | Villager |
| 3.5 | The farmer in the window | Connecting objects | Villager, Interface |
| 4 | Harvesting, and tasks with progress | Modelling work over time | Resources |
| 5 | Hunger, tiredness and choices | Decision logic | Villager |
| 6 | 100 days of survival | Time, balance, randomness | Time, Engine |
| 7 | Seasons and winter | Balancing, plotting results | Time, Threats |
| 8 | Wood and houses | Multi-step projects | Resources, Buildings |
| 9 | A second villager | Sharing work, conflicts | Villager |
| 10 | Families and generations | Relationships, saving data | Family |
| 11 | Animals | Composition, pathfinding | Economy, Threats |
| 12 | Neighbouring villages | Graphs, trade, emergence | Settlements, Relations |
| 13 | A tidy engine | Packages, fixed system order, config files, replay | Engine |
| 14 | Roles and skill | Data-driven rules, enums | Roles |
| 15 | Coins and trade | Invariants, supply and demand | Economy |
| 16 | Bonds, traits and gossip | Graphs of people, spreading models | Family, Social |
| 17 | Settlements that grow | Connected components, thresholds | Settlements, Roles, Resources |
| 18 | Law, health and belief | State machines for people, voting | Law, Social, Villager |
| 19 | A generated world | Noise, Voronoi regions, downhill flow | World, Nature |
| 20 | Territory, scouts and caves | Multi-source flood fill, visibility | World, Settlements, Knowledge |
| 21 | Many peoples | Relation scoring, predator and prey | Relations, Threats, Family |
| 22 | A language of their own | The naming game, set overlap | Language |
| 23 | Knowledge and history | Dependency graphs, template grammar | Knowledge, Time, Interface |
| 24 | The globe | 3D geometry, a second view | World, Interface, Engine |

Lessons 1 to 12 teach one farmer, then a village, then a living world. Lessons 13 to 23 can be reordered to follow your interest, as long as each feature's dependencies are met. Lesson 24 is the only one that adds a second view beside Pygame, and it stays a Python desktop program.

## Art

The sprite set covers every feature above except the 3D globe: tiles for all biomes, caves, rivers and ground states, sky and weather overlays, buildings with build stages, animals, items, props, interface pieces, and villagers in 26 roles and nine region colours with a recolour template. Its own README lists every file. A check on 1 January 2027 against the updated roadmap found a short list of missing art, and it was drawn the same day by assets/generate_sprites_2027_01.py: a drinking sprite for every villager, two fishing poses, firewood and planks, a quarry and a woodcutter's hut, fence corners and gates, and items for mushrooms, thatch, warm clothes, a water bucket and crystal.
