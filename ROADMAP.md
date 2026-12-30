# Vormir: roadmap

Vormir is a small village that runs itself. Villagers farm, build houses, raise families and try to survive the winter, and you watch. The village is the fun part, but the goal is to become a better programmer, so every stage teaches something specific.

## How to use this file

Write the code yourself, one test at a time. Try for 20 to 30 minutes before asking for a hint, and ask for a hint before a solution. Commit after every lesson and update the status table below.

To continue in a new chat, paste this whole file together with the code you are working on and this message:

> I'm building Vormir to practice Python, and I want to write every line myself. You are my tutor, not my coder, so never show me the finished solution. Give one small step at a time, with a skeleton that has `...` blanks and a comment on each. When I'm stuck, explain with a similar example from a different topic, such as candles or a thermostat, and use small tables to show what happens step by step. If I ask for more help, make the hint smaller and more concrete, not longer. When I paste code, review it like a pull request: say what's right first, then name each problem and ask a question that leads me to the fix. Have me run one test at a time with `python -m pytest -k name`, and remind me to commit after each step. I'm on the lesson marked "Now" in the status table.

## Status

| Lesson | You build | You learn | Status |
|---|---|---|---|
| 1 | Wheat that grows | Classes, state, testing | Done |
| 2 | A world drawn as text | Dictionaries, nested loops | Done |
| 2.5 | A Pygame window | Pixels, reusing a pattern | Done |
| 3 | A farmer who walks | Coordinates, `if`/`elif` | Done |
| 3.5 | The farmer in the window | Connecting objects | Done |
| 4 | Harvesting, and tasks with progress | Modelling work over time | Done |
| 5 | Hunger, tiredness and choices | Decision logic | **Now** |
| 6 | 100 days of survival | Time, balance, randomness | |
| 7 | Seasons and winter | Balancing, plotting results | |
| 8 | Wood and houses | Multi-step projects | |
| 9 | A second villager | Sharing work, conflicts | |
| 10 | Families and generations | Relationships, saving data | |
| 11 | Animals | Composition, pathfinding | |
| 12 | Neighbouring villages | Graphs, trade, emergence | |
| 13 | A tidy engine | Packages, fixed system order, config files, replay | |
| 14 | Roles and skill | Data-driven rules, enums | |
| 15 | Coins and trade | Invariants, supply and demand | |
| 16 | Bonds, traits and gossip | Graphs of people, spreading models | |
| 17 | Settlements that grow | Connected components, thresholds | |
| 18 | Law, health and belief | State machines for people, voting | |
| 19 | A generated world | Noise, Voronoi regions, downhill flow | |
| 20 | Territory, scouts and caves | Multi-source flood fill, visibility | |
| 21 | Many peoples | Relation scoring, predator and prey | |
| 22 | A language of their own | The naming game, set overlap | |
| 23 | Knowledge and history | Dependency graphs, template grammar | |
| 24 | The globe | Client and server, 3D geometry | |

**Where I stopped (30 Dec 2026).** Lesson 5 is half done. The farmer has `hunger` and `tiredness`, both rise by 5 every tick, and `choose_action` in `decisions.py` returns `"eat"`, `"sleep"`, `"harvest"` or `"plant"`, with five tests. The next step is Step 6: the world acts on the chosen word when the farmer has no task. After that come the roadmap's second question (when does a hungry farmer drop a task?) and my own idea of a fifth choice, `"wander"`.

## The files

| File | Its one job |
|---|---|
| `village/crops.py` | How one plant grows |
| `village/world.py` | What exists and where, and what happens each tick |
| `village/farmer.py` | Who the farmer is, how he moves, and how his needs rise |
| `village/tasks.py` | One piece of work: what kind, where, and how much is left |
| `village/decisions.py` | Chooses what the farmer does next, and changes nothing |
| `village/render.py` | Draws the world as text |
| `village/window.py` | Loads the sprites and draws the world in Pygame |
| `village/main.py` | Runs the text version |
| `village/test_*.py` | Prove that each part works |
| `assets/sprites/` | The pixel art, sorted into folders, with a README listing every file |

**The most important rule:** the simulation never knows how it is drawn. `world.py`, `crops.py` and `farmer.py` must never import Pygame. That is why you could add a window without changing the world.

## The bigger picture

This roadmap is the path, and three other things in the repo hold the rest. `docs/DESIGN.md` is the full design: the architecture, the libraries, the target folder layout and a feature map of every idea with what it depends on, the algorithm behind it and the lesson that delivers it. `docs/features.json` is the same feature map as data. `assets/sprites/` holds the pixel art, with its own README listing every file.

You do not need any of it for Part 1. Reach for the design when a lesson from Part 4 onward points at it, and paste `docs/DESIGN.md` into a new chat alongside this file when you get there.

Two facts connect the art to the code you already have. The tiles, crops and items are 16 by 16 pixels and `TILE` is 64, so scaling them by `SCALE = 4` fits a tile exactly. Not every sprite is that size, though: a villager is 20 by 20, a tree is 16 by 24 and a house is 48 by 48. So scale every sprite by 4 and let it keep its own shape, then place it centred across its tile with its feet on the tile's bottom edge. And the needs in Lesson 5 run from 0 (fine) to 100 (collapse), while a bar on screen should be full when things are fine, so a bar shows 100 minus the need.

## Things worth remembering

**The dot rule.** Inside a class, use `self.x`. Outside it, use the object's name, such as `farmer.x` or `world.height`.

**Where was this name created?** Every name must be a parameter, something made earlier in the function, or something at the top of the file. If it is none of those, you get a `NameError`.

**Class or object.** `Wheat` with a capital is the recipe. `crop` in lowercase is one plant made from it.

**Positions.** Crops are stored in `world.crops` with the key `(x, y)`. `x` goes right, and `y` goes **down**.

**Reading errors.** In `assert A == B`, A is what your code gave and B is what the test wanted.

| Error | Usually means |
|---|---|
| `NameError` | The name was never created here |
| `AttributeError` | The object has nothing with that name |
| `KeyError` | The dictionary has no such key |

**Recipe, batch, box.** `load_sprites` is the recipe, `load_sprites()` makes a fresh batch, and `sprite` is the box that was already made. Brackets mean "do it now". The same goes for `default_factory`, which wants the recipe and no brackets.

**Load once, draw often.** Anything that reads a file belongs before the loop in `main()`, never inside `draw`, which runs 60 times a second.

**Labels after labels.** In a call, once one argument has a name, such as `farmer=world.farmer`, every argument after it needs a name too.

**Ground first.** Draw in the order things are stacked: the tile, then the crop, then the villager.

**Store or compare.** `=` stores a value and `==` asks whether two values are equal. An `assert` always asks.

**Nothing is not a word.** `None` is Python's "nothing here". `"None"` in quotes is a piece of text, and so is not nothing.

**Tuples.** `(4, 7)` with round brackets is a tuple, not a list. It cannot be changed, which is why it can be a dictionary key. When a method wants an x and a y, split it with `target[0]` and `target[1]`.

**Has or does.** Something an object has is read without brackets, such as `world.food` or `task.is_done`. Something it does is called with brackets, such as `world.plant(2, 1)` or `task.work()`.

**Inside the loop or after it.** A line indented under a `for` runs once per round. A line that lines up with the `for` runs once, afterwards.

**A number with a name.** A number I chose myself, such as `HUNGRY = 70`, gets a name in capitals at the top of the file, and the code uses the name.

**Commands**

```powershell
.\.venv\Scripts\Activate.ps1        # start of every session
python -m pytest                    # all tests
python -m pytest -k steps_right     # only tests with this in the name
python village/window.py            # watch the village
```

---

# Part 1: One farmer who survives

## Lesson 3: A farmer who walks

The farmer has a position and takes one step per call, sideways first and then up or down.

```python
# village/test_farmer.py
from farmer import Farmer

def test_farmer_steps_right():
    farmer = Farmer(x=0, y=0)
    farmer.step_towards(2, 0)
    assert (farmer.x, farmer.y) == (1, 0)

def test_farmer_steps_up():
    farmer = Farmer(x=3, y=3)
    farmer.step_towards(3, 1)
    assert (farmer.x, farmer.y) == (3, 2)

def test_farmer_arrives_and_stays():
    farmer = Farmer(x=0, y=0)
    for _ in range(10):
        farmer.step_towards(2, 1)
    assert (farmer.x, farmer.y) == (2, 1)
```

**Hints.** He needs two fields. There are four directions, so there are four checks. Using `elif` means that only one of them runs per call.

**Stretch.** No test covers walking left. Write one.

**Think about it.** What would happen if you used four separate `if`s instead of `elif`?

## Lesson 3.5: The farmer in the window

Give the world a farmer, draw him, and send him to the nearest ripe wheat. Do it in three small steps: first draw him standing still, then make him walk to a fixed tile, and only then let him find the wheat himself.

**Hints.** Draw the farmer after the tiles, or they will cover him. `pygame.draw.circle` needs a centre point, and the centre of a tile is half a `TILE` in from its left and top. The distance between two tiles is the steps across plus the steps down, so look up `abs()`. To find the nearest wheat, look up `min()` with `key=`.

**Prove it with tests.** With two ripe plants, he picks the closer one. With no ripe wheat, the function returns `None` and nothing crashes.

**Think about it.** If two plants are equally close, which one does he pick? Does it matter?

## Lesson 4: Harvesting, and tasks with progress

First, let the world harvest a crop and store the food:

```python
# add to village/test_world.py
def test_harvesting_ripe_wheat_gives_food_and_clears_the_tile():
    world = World(width=3, height=2)
    world.plant(0, 1)
    for _ in range(3):
        world.tick()
    world.harvest(0, 1)
    assert world.food == 5
    assert (0, 1) not in world.crops

def test_unripe_wheat_cannot_be_harvested():
    world = World(width=3, height=2)
    world.plant(0, 1)
    world.harvest(0, 1)
    assert world.food == 0
    assert (0, 1) in world.crops
```

Then make work take time. A task knows what to do, where, and how much work is left:

```python
# village/test_tasks.py
from tasks import Task

def test_work_brings_a_task_closer_to_done():
    task = Task(kind="harvest", target=(4, 7), work_left=3)
    task.work()
    assert task.work_left == 2
    assert not task.is_done

def test_task_is_done_when_no_work_is_left():
    task = Task(kind="harvest", target=(4, 7), work_left=1)
    task.work()
    assert task.is_done
```

**Hints.** `is_done` is worked out from `work_left`, just as `stage` was worked out from `age`. Each tick, a farmer with a task either walks towards its target or, if he is already there, works on it. When it is done, the world carries out the result.

**Why it matters.** Building a house in Lesson 8 is the same class with a bigger `work_left`.

**Think about it.** What should `work()` do if the task is already done?

## Lesson 5: Hunger, tiredness and choices

The farmer gets hungrier and more tired every tick. When he has no task, a separate function chooses what he does next. Let both needs run from 0 (fine) to 100 (he collapses), and start them at 0.

```python
# village/test_decisions.py
from decisions import choose_action
from farmer import Farmer
from world import World

def test_hungry_farmer_eats_when_there_is_food():
    farmer = Farmer(x=0, y=0, hunger=90)
    world = World(width=3, height=2, food=5)
    assert choose_action(farmer, world) == "eat"

def test_tired_farmer_sleeps():
    farmer = Farmer(x=0, y=0, tiredness=90)
    world = World(width=3, height=2)
    assert choose_action(farmer, world) == "sleep"

def test_rested_farmer_harvests_ripe_wheat():
    farmer = Farmer(x=0, y=0)
    world = World(width=3, height=2)
    world.plant(1, 1)
    for _ in range(3):
        world.tick()
    assert choose_action(farmer, world) == "harvest"

def test_rested_farmer_plants_when_nothing_is_ripe():
    farmer = Farmer(x=0, y=0)
    world = World(width=3, height=2)
    assert choose_action(farmer, world) == "plant"
```

**Hints.** Start with plain rules in order of importance. `choose_action` should only *return* a choice and never change anything, which is what makes it so easy to test.

**Decided so far.** Harvesting takes 2 ticks of work and gives 5 food. Hunger and tiredness each rise by 5 per tick. He counts as hungry from 70 and tired from 80. The rules are checked in order: eat, sleep, harvest, plant. A starving and exhausted farmer with an empty store and ripe wheat rests first, so that he has the energy to walk there, and a test pins that down.

**Decide, then write a test for it.** He is starving *and* exhausted, the storehouse is empty, and the wheat is ripe. What does he do? And if he gets hungry halfway through a task, when does he drop it?

**Stretch.** When the rules get messy, give every action a score and pick the highest. Keep the old tests, and check that they still pass.

## Lesson 6: 100 days of survival

**Fix time first.** So far, one tick has been one day. But the farmer takes one step per tick, so crossing the field would take him over a week. Make a day last several ticks, for example 24, and decide how many ticks wheat now needs to ripen. Keep these numbers as named constants in one place.

Then run the simulation for 100 days without a window. When something is random, create one `random.Random(seed)` and pass it along, so that every run can be repeated exactly.

**Prove it with tests.** The same seed gives exactly the same village after 100 days. A farmer with no food and no crops starves. With your chosen numbers, he survives all 100 days.

**Think about it.** In which order should things happen within a tick: crops, hunger, choice, movement? Try two different orders and see whether the result changes.

**Part 1 is finished when** you can open the window, leave it alone, and come back to a living farmer.

---

# Part 2: A village

From here on, write the tests yourself before the code. Each lesson says what they should prove.

## Lesson 7: Seasons and winter

Crops stop growing in winter, so food must be stored in advance. Work out the season from the day number instead of storing it, as you did with `stage`. The operators `%` and `//` will help. Change the grass colour with the season, so you can see winter coming.

**Prove it with tests.** Day 0 is spring, and spring returns after a full year. Wheat doesn't age in winter. A farmer with an empty storehouse doesn't survive it.

**Experiment.** Run 100 villages with different seeds and plot the stored food over time with matplotlib. Which single number decides whether he survives?

## Lesson 8: Wood and houses

Add trees, wood, and a house that takes several steps: choose a spot, fetch the wood, then build for a few days. A building site must remember its progress if the farmer leaves to eat.

To choose a spot, score every free tile by its distance to the fields and other houses, then take the best one. Small changes to the score will give villages with very different shapes.

**Prove it with tests.** Building can't start without enough wood. A half-built house keeps its progress. Nothing is built on top of a crop.

## Lesson 9: A second villager

Rename `Farmer` to `Villager`, and turn the world's one farmer into a list. Your tests will tell you what you broke, and that is their real value.

Now the interesting problem appears: two villagers want the same wheat. Let the world keep a list of jobs, where each villager claims one before walking to it.

**Prove it with tests.** Two villagers never claim the same job. If a villager dies, the job becomes free again.

**Think about it.** If the first villager in the list always chooses first, is that fair? How could you change it without losing repeatable runs?

## Lesson 10: Families and generations

Villagers get an age, parents and a home. A couple needs a free house before having children, so **houses control the population**:

```
spare food -> wood -> new house -> children -> more mouths -> more fields
```

Children eat but can't work yet, and old villagers eventually die. Save and load the village as JSON, storing an `id` for each parent rather than the villager itself.

**Prove it with tests.** No free house means no children. A village that is saved and loaded again is identical. No villager is their own ancestor.

**Experiment.** Plot the population over 50 years. Look for baby booms, and for what happens the winter after one.

---

# Part 3: A living world

## Lesson 11: Animals

Deer graze, wolves hunt, and chickens can be tamed. You might reach for a big `Animal` class with many subclasses. Try composition first: small parts such as "can move", "gets hungry" and "can be hunted", combined differently for each animal.

Add water or rocks as obstacles, and replace `step_towards` with real pathfinding. Write breadth-first search (BFS) first, then A*, and compare how many tiles each has to look at.

**Prove it with tests.** The path goes around a wall. If there is no way through, the function says so instead of looping forever.

**Scale.** Fill a large map with animals until it gets slow. Measure with `cProfile` *before* optimising, because the slow part is often not where you expect.

## Lesson 12: Neighbouring villages

Several villages trade what they have too much of, quarrel over land, and split when they get too crowded. The villages and the roads between them form a graph.

Let the world record every important event, such as a birth, a new house or a hard winter. From that list you can write the history of the village, and perhaps even draw it as comic panels.

**Prove it with tests.** Trade never creates or destroys food. Every event in the history has a date and somebody it happened to.

---

# Part 4: A society

From here on the lessons are larger and less spelled out. Each one names what to build and what the tests should prove, and `docs/DESIGN.md` holds the detail: every feature, what it depends on and the algorithm behind it.

## Lesson 13: A tidy engine

By now the simulation has grown inside one folder. Sort it into two packages, one that simulates and one that draws, and make the world run its parts in a fixed, named order each tick. Move every number you have tuned by hand, such as how fast hunger rises, into one config file. Then use the event list from Lesson 12 and the seed from Lesson 6 to replay a saved village from its first day.

**Prove it with tests.** Nothing in the engine package imports Pygame, and a test checks that for you. Changing a number in the config file changes the result without touching code. A replay from the same seed and the same commands ends in the identical village.

**Think about it.** Why does the order of the systems matter for a repeatable run?

## Lesson 14: Roles and skill

Villagers stop being interchangeable. Start with three roles, farmer, woodcutter and builder, described as data rather than as three classes. A villager who repeats a job gets faster at it, and two who often work side by side become a crew that works better together.

**Prove it with tests.** A new role can be added by editing the role file only. Skill rises with practice and never past its limit. A villager without the right tool cannot take a job that needs it.

**Think about it.** What should a village do when everyone wants to be a woodcutter?

## Lesson 15: Coins and trade

Until now food and wood belonged to the village. Give each villager their own inventory and coins. When one has more than they need and another has too little, a sale moves goods one way and coins the other at a fixed price. Once that works, let the price creep up when a thing is scarce and down when it is plentiful.

**Prove it with tests.** A sale never creates or destroys goods or coins. Nobody can spend coins they do not have. With plenty of wheat and little wood, wood ends up costing more.

**Think about it.** Where do the first coins come from, and what happens to prices if you hand out too many?

## Lesson 16: Bonds, traits and gossip

Every pair of villagers gets a number for how much they like each other, which rises when they work or eat together and falls after a quarrel. Each villager is born with a few traits that tilt their choices, and remembers the last few things done to them. News then travels from one villager to the next when they meet, instead of everyone knowing everything at once.

**Prove it with tests.** Liking between two villagers is the same whichever one you ask. A piece of news cannot reach a villager who has met nobody. Couples from Lesson 10 now form between villagers who like each other.

**Think about it.** A villager acts on news that is no longer true. Is that a bug or a feature?

---

# Part 5: A civilisation

## Lesson 17: Settlements that grow

Houses that stand close together become a settlement with a name and a shared storehouse. A settlement moves through stages, camp, hamlet, village and town, as it gains buildings, and each stage unlocks new roles such as cook, herder, teacher and blacksmith. Food now goes through steps, wheat to flour to bread, and raw food spoils unless it is cooked or stored.

**Prove it with tests.** Two houses side by side are one settlement, and two far apart are two. A stage is never skipped. Bread cannot be made without flour, and spoiled food feeds nobody.

**Think about it.** A school costs food now and pays off when the children grow up. How would you show that delay in a plot?

## Lesson 18: Law, health and belief

Give the settlement an inner life. Sickness spreads between villagers who live close together, and a healer slows it. A hungry or resentful villager may steal, the households gather to judge them, and the judgement can be a fine, a duty or exile. Mood becomes a fifth need, lifted by feasts, music and free time.

**Prove it with tests.** Sickness cannot jump to a villager with no sick neighbour. An exiled villager no longer belongs to any settlement. Mood never leaves its range.

**Think about it.** What stops an outlaw from simply walking back in?

## Lesson 19: A generated world

Stop placing tiles by hand. Generate the map from a seed, with height, warmth and wetness deciding the biome of each tile. Let rivers run downhill to the sea, let the map wrap so that walking east brings you back from the west, and give the top and bottom rows ice. Add weather, wind, temperature and soil that wears out when the same crop is grown year after year.

**Prove it with tests.** The same seed gives the same map. Every river tile has a lower or equal neighbour until it reaches the sea. Walking off the east edge arrives on the west.

**Think about it.** Your code has added and subtracted one from x and y since Lesson 3. How many places need to change for the map to wrap, and how could that be one place?

## Lesson 20: Territory, scouts and caves

Each tile now belongs to the nearest settlement, which draws borders. Tiles nobody has visited stay hidden until a scout explores them, and what a scout learns becomes a map that can be traded. Mountains get cave entrances that lead to a dark biome with ore and mushrooms.

**Prove it with tests.** Every reachable tile belongs to exactly one settlement. A hidden tile gives away nothing about what is on it. A villager without a torch cannot see inside a cave.

**Think about it.** Territory, nearest wheat, sickness and fog are the same algorithm in different clothes. What do they share?

## Lesson 21: Many peoples

Settlements keep a number for how much they like each other. It rises with trade and marriages and falls with jealousy and competition for the same forest. High liking makes allies who share food in winter, and low liking ends in raids, which guards and allies answer. Clans from the caves hunt and raid but do not farm, and can be fought, paid, traded with or won over. Villagers wear their region's colour and change it when they join another.

**Prove it with tests.** A raid cannot start between allies. A clan that has joined a settlement is no longer a threat to it. A villager who changes region changes colour and nothing else.

**Think about it.** Jealousy is only one number falling. Why does it still feel like a story when you watch it?

## Lesson 22: A language of their own

Villagers start without shared words. When one needs to tell another about a thing, they invent a word for it. If the listener knows the word, both keep it and drop their other words for that thing, and if not, the listener learns it. Repeat this and a settlement ends up with one word per thing, while settlements that rarely meet end up with different ones.

**Prove it with tests.** After enough conversations a settlement agrees on one word for each thing. Two isolated settlements almost never agree with each other. The more words two villagers share, the more of a message gets through.

**Think about it.** Nobody chose the winning word. Where did the decision come from?

## Lesson 23: Knowledge and history

Scholars, teachers and inventors produce knowledge, which a settlement spends on advancements along five tracks, where each advancement needs the ones before it. A library keeps knowledge when its people die, and ruins let later settlements recover what was lost. Turn the event list into a readable chronicle with named eras, and add a view where you can follow one villager, open a family tree and jump to bookmarked moments.

**Prove it with tests.** An advancement cannot be gained before the ones it depends on. A settlement without a library loses knowledge when its last elder dies. Every line in the chronicle comes from an event.

**Think about it.** If the chronicle exaggerates a little with each retelling, at what point has it stopped being history?

---

# Part 6: The globe

## Lesson 24: The globe

Put a server around the engine that sends the state of the world to a browser and accepts commands back. Then replace the flat map with a sphere of hexagon tiles drawn in 3D. If the sim has only ever asked the world for a tile's neighbours, the systems do not change at all.

**Prove it with tests.** The engine runs the same with and without a browser connected. Every tile on the sphere has five or six neighbours, and exactly twelve have five. A command sent from the browser takes effect on the next tick and not before.

**Think about it.** Which decision in which early lesson made this last step possible?

---

# Side quests

| Quest | Good time | What it adds | Status |
|---|---|---|---|
| Pixel-art sprites instead of squares | After Lesson 3.5 | Loading images from `assets/sprites/`, scaling by 4 | Done |
| The farmer faces the way he walks | Any time now | A new field with a test in `farmer.py`, then one lookup in the window | |
| Varied grass with `grass_a`, `grass_b` and `grass_c` | Any time now | Picking by position, so a tile never changes its mind | |
| Villagers wander when there is nothing useful to do | After Lesson 5 | A fifth word from `choose_action`, and a random step with a seed | |
| Pause and speed keys | After Lesson 5 | Handling input | |
| Click a villager to see a panel with name and need bars | After Lesson 5 | From pixels back to tiles | |
| A day and night cycle | After Lesson 6 | Blending colours | |
| Walking animation | After Lesson 6 | Frames over time, with `walk_a` and `walk_b` | |
| Claude Code as a reviewer | After Lesson 6 | Reading and judging others' code | |
| Sleeping in a house or by a fire | After Lesson 8 | A place as a resource | |
| Random names for villagers | After Lesson 9 | Combining lists, seeded choice | |
| Recolouring a sprite in code | After Lesson 21 | Working on pixels | |

For the last one, begin with a solid set of tests. Ask it to review one file, or to write tests that try to break your code, before you ever ask it to add a feature. Read every change before you accept it.

# Notebook

Write a line or two after each lesson: what was hard, and what finally made it click. In a few months, this will be the most useful part of the file.

| Lesson | What I learned |
|---|---|
| 1 | |
| 2 | |
| 2.5 | |
| 3 | |
| 3.5 |  |
| 4 | |
| 5 | |
| Sprites | the way to approach the loading_sprite was nice, so every image becomes a dictionary |