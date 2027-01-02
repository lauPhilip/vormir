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
| 24 | The globe | 3D geometry, a second view | |

**Where I stopped (1 Jan 2027).** Lesson 5 is half done. The farmer has `hunger` and `tiredness`, both rise by 5 every tick, and `choose_action` in `decisions.py` returns `"eat"`, `"sleep"`, `"harvest"` or `"plant"`, with five tests. The next thing to write is Step 6a, the farmer's `eat` method, and the whole of Step 6 is laid out under Lesson 5. Over New Year the roadmap took on many new ideas. The handful closest to where I am are in the Next table near the end, and the rest is a menu to pick from.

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

## Design rules

These decide what belongs in Vormir. When a new idea comes up, check it against them first.

| Rule | What it means |
|---|---|
| The simulation never knows how it is drawn | The most important rule, from above. The text view and the Pygame window already prove it, and the globe will be a third view |
| A village you watch | A mechanic fits if the villagers do it by themselves, and does not fit if it needs someone to play |
| A Python desktop app | Vormir stays in Python and on the desktop. There is no browser, server or JavaScript, so everything is one language and one program |
| No language models inside Vormir | Every behaviour and every line of text comes from code and data I wrote. Methods I train myself on Vormir's own runs, such as Q-learning or a small neural net, are fine |
| Unpredictable to watch, repeatable to run | All randomness goes through one seeded `random.Random`. With a fixed seed a test checks the exact result, and over many choices it checks the tendency |
| The map remembers what happened on it | Every action leaves a mark, so the history of a village can be read by looking at it |
| A resource earns its place | Only add a resource if someone needs it and it is scarce somewhere. Otherwise it is one more number in the store |

Four mechanics are left out on purpose, because each would turn the simulation into a game that is played: the watcher placing buildings, quests handed to the watcher, controlling one villager, and a tech tree to click through.

The marks the map can carry are listed here so they stay in view. Most of them arrive in a later lesson.

| What happened | The mark it leaves | Lesson |
|---|---|---|
| People walk the same way often | A path wears in | After 6 |
| A tree is felled | A stump, then a sapling, then a tree again | 8 |
| The same crop is grown year after year | Poor soil, then fallow land | 19 |
| A farm is abandoned | Weeds, wildflowers, then saplings | 10 |
| A house is abandoned | Ruins | 23 |
| Someone dies | A gravestone | 10 |
| A fire passes | Burnt tiles that slowly turn green | 19 |

## The bigger picture

This roadmap is the path, and three other things in the repo hold the rest. `docs/DESIGN.md` is the full design: the architecture, the libraries, the target folder layout and a feature map of every idea with what it depends on, the algorithm behind it and the lesson that delivers it. `docs/features.json` is the same feature map as data. `assets/sprites/` holds the pixel art, with its own README listing every file.

The design already describes some of what was added to this roadmap in January 2027, such as regrowth, carrying, thirst, loanwords, interpreters, writing and the library. Where the two overlap, the roadmap says when to build it and the design says how it connects.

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

**Step 6: the world acts on his choice.** `choose_action` answers with a word, and nothing listens to it yet. Connect the words one at a time, each with its own test.

| Step | What | Also in this step |
|---|---|---|
| 6a | The farmer can eat. Hunger goes down by one meal and never below 0 | Neither need ever goes above 100 |
| 6b | The world asks `choose_action` when he has no task, and `"eat"` takes food from the store | The store is a place: a storehouse tile he walks to, with an eat task that has a target like harvest. He starts at a home tile and not in the corner. The farmer remembers the word he chose, so the window can print one line per tick and later pick the right sprite. The world itself never prints |
| 6c | `"sleep"` is a task, and sleep takes time | A finished task does what its `kind` says, so only a harvest task harvests. Tiredness must not rise while he sleeps. Then show the eat and sleep sprites, a `zzz` bubble and the food count in the window |
| 6d | `"harvest"` is started by the choice and not automatically | Some older world tests will go red. For each one, decide whether the test or the code is out of date |
| 6e | The world knows what each tile is: grass, soil, water or rock. `plant` works only on soil and only on the map, and he plants on the nearest free soil | Planting costs 1 food as seed, so eating and planting compete. When there is no free soil he needs a word for nothing to do, such as `"wander"`. A set fits well for the soil tiles |
| 6f | He gets hungry halfway through a task. Decide when he drops it, then write the test | This is the roadmap's second question below |

**Decide, then write a test for it.** He is starving *and* exhausted, the storehouse is empty, and the wheat is ripe. What does he do? And if he gets hungry halfway through a task, when does he drop it?

**Stretch.** When the rules get messy, give every action a score and pick the highest. Keep the old tests, and check that they still pass. Three things build on that and make him harder to predict. Give each villager his own limits, so "hungry at" and "tired at" become fields instead of constants. Add a little seeded noise to the scores, so a hungry man usually eats but sometimes finishes the row first. And try degrees instead of hard limits, where "a bit hungry" and "very tired" score differently, which is called fuzzy logic.

## Lesson 6: 100 days of survival

**Fix time first.** So far, one tick has been one day. But the farmer takes one step per tick, so crossing the field would take him over a week. Make a day last several ticks, for example 24, and decide how many ticks wheat now needs to ripen. Keep these numbers as named constants in one place.

Then run the simulation for 100 days without a window. When something is random, create one `random.Random(seed)` and pass it along, so that every run can be repeated exactly.

**Prove it with tests.** The same seed gives exactly the same village after 100 days. A farmer with no food and no crops starves. With your chosen numbers, he survives all 100 days.

**Think about it.** In which order should things happen within a tick: crops, hunger, choice, movement? Try two different orders and see whether the result changes.

**Added in January 2027.** Take these when you reach the lesson, a few at a time.

| Addition | What it means |
|---|---|
| Foraging | Berry bushes that empty and regrow, a second food source that keeps him alive before the first harvest. A second kind of task and a regrowth timer, with `bush_berries`, `bush_empty` and `item_berries` |
| A day rhythm | He works by day and sleeps at night, instead of whenever tiredness hits 80. The time of day is worked out from the tick number with `%` |
| The world's clock | Tick, day and time of day in one place, shown in the top bar |
| Things that stand on a tile | Trees, bushes and rocks as things the world knows about, which foraging and Lesson 8 both need |
| Thirst | A third need beside hunger and tiredness. He drinks at a river or a well, with `icon_thirst` and `well` |
| Fishing | Another way to eat, with `item_fish` |
| Mistakes | A small seeded chance that a harvest gives less or a task takes longer. Test the average over many runs |
| Whims | Now and then he does something useless, such as wandering or sitting by the fire |
| Work is more tiring than walking | Tiredness rises faster while he works on a task. This is tuning |
| Rules that must always hold | A test that runs 1,000 random ticks and checks that food is never negative and no need leaves 0 to 100 |

**Part 1 is finished when** you can open the window, leave it alone, and come back to a living farmer.

---

# Part 2: A village

From here on, write the tests yourself before the code. Each lesson says what they should prove.

## Lesson 7: Seasons and winter

Crops stop growing in winter, so food must be stored in advance. Work out the season from the day number instead of storing it, as you did with `stage`. The operators `%` and `//` will help. Change the grass colour with the season, so you can see winter coming.

**Prove it with tests.** Day 0 is spring, and spring returns after a full year. Wheat doesn't age in winter. A farmer with an empty storehouse doesn't survive it.

**Experiment.** Run 100 villages with different seeds and plot the stored food over time with matplotlib. Which single number decides whether he survives?

**Added in January 2027.** Take these when you reach the lesson, a few at a time.

| Addition | What it means |
|---|---|
| Firewood and warmth | Wood that is burned is gone, so in winter the village chooses between building and staying warm. Cold is a fourth need that only matters in winter and is met by a fire, a house or warm clothes, with `bubble_cold`, `icon_temperature` and the campfires |
| Watered soil | Wheat grows faster on watered soil, either close to water or watered by hand as a task, with `soil_watered` |
| The season on the clock | The season joins the day in the top bar |
| A small event deck | A shuffled, seeded pile of a few events, such as a storm, a blight and a good year. The full deck comes in Lesson 19 |
| Let the computer tune the numbers | Run hundreds of villages with different values and search for the set where about half survive the winter. Start with hill climbing |

**A crop calendar, added on 2 January 2027.** Today there is one crop, and it can be planted at any time. With a calendar, every crop has its own window in the year: when it is sown, how long it grows and when it is ready. Harvests then spread over the year, he has to choose what to plant, and a wrong choice in April shows up as hunger in October. It also gives winter a second act, the hungry gap in early spring before the first crop is ready.

Do not write a class for each crop. Turn `Wheat` into one general `Crop` that reads its numbers from a table, so adding a crop means adding a row. Your existing tests will tell you if the change broke anything. Start with three or four crops and balance them before adding more.

| Crop | Season | Sow from | Ready by | Food |
|---|---|---|---|---|
| Lettuce | Cool | January | May | Little, but early |
| Peas | Cool | February | June | Some |
| Wheat | Warm | April | September | A lot, and it stores well |
| Cabbage | Cool | July | November | Some, and late |

The split into cool and warm crops starts to matter in Lesson 19, when each biome has its own temperature. The clock in the top bar shows the month. The learning quest "What to plant" in the menu becomes a real problem once there is a calendar.

**Prove these with tests too.** A crop cannot be sown outside its months. Two crops sown on the same day are ready on different days. Adding a row to the table gives a new crop without any new code.

Each new crop needs its own art: three or four growth stages and an item. Only wheat and one generic crop have them today, so the others are still to draw, with `assets/generate_sprites_2027_01.py` as the model.

## Lesson 8: Wood and houses

Add trees, wood, and a house that takes several steps: choose a spot, fetch the wood, then build for a few days. A building site must remember its progress if the farmer leaves to eat.

To choose a spot, score every free tile by its distance to the fields and other houses, then take the best one. Small changes to the score will give villages with very different shapes.

**Prove it with tests.** Building can't start without enough wood. A half-built house keeps its progress. Nothing is built on top of a crop.

**Resources for building, added in January 2027.** Every resource follows the pattern you wrote for wheat, and your `Task` already fits all of them.

| Step | Wheat, which you have | Wood | Stone |
|---|---|---|---|
| A thing stands on a tile | Ripe wheat | A tree | A rock |
| A task with work left | Harvest, 2 ticks | Chop, longer | Quarry, longer still |
| The result goes in the store | 5 food | Wood | Stone |
| What is left on the tile | Bare soil | A stump | A worn-out rock |
| Does it come back? | When replanted | Yes, slowly, or faster if someone plants a sapling | No |

Trees grow back and stone does not, so a village that builds a lot clears its forest and uses up its rocks, and must walk further or replant.

| Addition | What it means |
|---|---|
| One store for several goods | `world.food` becomes a stock with food, wood and stone in it. A dictionary fits well |
| Chop, and the stump that follows | Stump, then sapling, then tree, each after a number of days, with `tree`, `stump`, `sapling` and `item_log` |
| Plant a tree | A new word for `choose_action`, chosen when wood is short and trees are far away |
| Quarry stone | Rocks that wear out for good, with `rock`, `rock_depleted` and `item_stone` |
| Buildings with a price | A house costs wood, and a bigger building costs wood and stone |
| A well | A small building that costs stone, so a village away from the river can still drink |
| Carrying | A villager holds only a few goods at a time, so a harvest means trips back to the store. Later a wheelbarrow or cart carries more |

Mining ore, smelting iron and making tools stay later, with roles and tools in Lesson 14 and the caves in Lesson 20.

**Prove these with tests too.** A felled tree gives wood and leaves a stump. A stump becomes a tree again after enough days. A worn-out rock gives nothing. The stock never goes below zero.

## Lesson 9: A second villager

Rename `Farmer` to `Villager`, and turn the world's one farmer into a list. Your tests will tell you what you broke, and that is their real value.

Now the interesting problem appears: two villagers want the same wheat. Let the world keep a list of jobs, where each villager claims one before walking to it.

**Prove it with tests.** Two villagers never claim the same job. If a villager dies, the job becomes free again.

**Think about it.** If the first villager in the list always chooses first, is that fair? How could you change it without losing repeatable runs?

**Added in January 2027.** Take these when you reach the lesson, a few at a time.

| Addition | What it means |
|---|---|
| One at a time | Only one villager can use the well, the mill or the anvil at once, and the others wait or go elsewhere. In real software this is called resource locking |
| A tile remembers who works it | Each soil tile has an owner or nobody, and villagers prefer their own field. Nothing is drawn for it |
| Techniques to try here | A priority queue for the job list, and assigning villagers to jobs so the total walking is smallest. Both are in the Algorithms table of the menu |

## Lesson 10: Families and generations

Villagers get an age, parents and a home. A couple needs a free house before having children, so **houses control the population**:

```
spare food -> wood -> new house -> children -> more mouths -> more fields
```

Children eat but can't work yet, and old villagers eventually die. Save and load the village as JSON, storing an `id` for each parent rather than the villager itself.

**Prove it with tests.** No free house means no children. A village that is saved and loaded again is identical. No villager is their own ancestor.

**Experiment.** Plot the population over 50 years. Look for baby booms, and for what happens the winter after one.

**Added in January 2027.** Take these when you reach the lesson, a few at a time.

| Addition | What it means |
|---|---|
| Household land | A household with a house, such as a farmer with a partner and children, claims the house and the land around it. Every tile within a few steps belongs to it, using the `distance` function from Lesson 3.5, and a larger household claims more. Ownership is a fact the world knows, and nothing is drawn for it |
| Shared land | Unowned land stays open: forest, meadow, paths and the common store. One design question is still open, which is whether a village has a common field beside the private plots or private plots only |
| Care shows | Owned land that is tended gets richer, and land whose owner is away or dead goes wild |
| Land is inherited | Land is split among the children, so big farms break into narrow strips over generations |
| A gravestone | The dead leave a mark on the map |
| Techniques to try here | Stable matching for pairing couples. It is in the Algorithms table of the menu |

---

# Part 3: A living world

## Lesson 11: Animals

Deer graze, wolves hunt, and chickens can be tamed. You might reach for a big `Animal` class with many subclasses. Try composition first: small parts such as "can move", "gets hungry" and "can be hunted", combined differently for each animal.

Add water or rocks as obstacles, and replace `step_towards` with real pathfinding. Write breadth-first search (BFS) first, then A*, and compare how many tiles each has to look at.

**Prove it with tests.** The path goes around a wall. If there is no way through, the function says so instead of looping forever.

**Scale.** Fill a large map with animals until it gets slow. Measure with `cProfile` *before* optimising, because the slow part is often not where you expect.

**Added in January 2027.** Take these when you reach the lesson, a few at a time.

| Addition | What it means |
|---|---|
| Fences | Built only around what needs protecting, which is a crop field or an animal pen. Never around a house, a wood or open grass. A fence costs wood and work, like a small house, and animals cannot walk through it. It exists because deer eat unfenced crops and livestock wander off. To place it, each field tile looks at its four neighbours and gets a fence on every side that is not field |
| Animal products | Meat, hides, wool, milk and eggs, so food no longer depends only on the harvest |
| Water in the way | He walks around a pond or river until someone builds a bridge, with `path_bridge` |
| Techniques to try here | Dijkstra with terrain costs between BFS and A*, boids for flocks and herds, and a spatial grid for "who is near me" at the scale step. All three are in the Algorithms table of the menu |

## Lesson 12: Neighbouring villages

Several villages trade what they have too much of, quarrel over land, and split when they get too crowded. The villages and the roads between them form a graph.

Let the world record every important event, such as a birth, a new house or a hard winter. From that list you can write the history of the village, and perhaps even draw it as comic panels.

**Prove it with tests.** Trade never creates or destroys food. Every event in the history has a date and somebody it happened to.

**Added in January 2027.** Take these when you reach the lesson, a few at a time.

| Addition | What it means |
|---|---|
| A small event list sooner | You can print events to the terminal long before this lesson, for example "day 12: first harvest". This lesson turns that list into history |
| Techniques to try here | A minimum spanning tree for the cheapest road network between settlements. It is in the Algorithms table of the menu |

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

**Added in January 2027.** Take these when you reach the lesson, a few at a time.

| Addition | What it means |
|---|---|
| Boredom | The longer a villager repeats one kind of task, the lower it scores, so he switches by himself |
| Tools from ore | Mining ore and smelting iron give tools that make work faster |

## Lesson 15: Coins and trade

Until now food and wood belonged to the village. Give each villager their own inventory and coins. When one has more than they need and another has too little, a sale moves goods one way and coins the other at a fixed price. Once that works, let the price creep up when a thing is scarce and down when it is plentiful.

**Prove it with tests.** A sale never creates or destroys goods or coins. Nobody can spend coins they do not have. With plenty of wheat and little wood, wood ends up costing more.

**Think about it.** Where do the first coins come from, and what happens to prices if you hand out too many?

**Added in January 2027.** Take these when you reach the lesson, a few at a time.

| Addition | What it means |
|---|---|
| Land has a price | Land can be bought and sold for coins, so one family may slowly own half the valley |

## Lesson 16: Bonds, traits and gossip

Every pair of villagers gets a number for how much they like each other, which rises when they work or eat together and falls after a quarrel. Each villager is born with a few traits that tilt their choices, and remembers the last few things done to them. News then travels from one villager to the next when they meet, instead of everyone knowing everything at once.

**Prove it with tests.** Liking between two villagers is the same whichever one you ask. A piece of news cannot reach a villager who has met nobody. Couples from Lesson 10 now form between villagers who like each other.

**Think about it.** A villager acts on news that is no longer true. Is that a bug or a feature?

**Added in January 2027.** Take these when you reach the lesson, a few at a time.

| Addition | What it means |
|---|---|
| Messages | Every exchange is a small message with a topic, a subject and a place, such as "wolves, seen, north field". It is used for news and gossip here, for warnings in Lessons 11 and 21, for trade offers in Lesson 15 and for teaching in Lesson 17. From Lesson 22, language decides how much of a message arrives |
| He only knows what he has seen | A villager walks to where wheat was ripe and may find it gone. The world and what a villager believes become two different things |

---

# Part 5: A civilisation

## Lesson 17: Settlements that grow

Houses that stand close together become a settlement with a name and a shared storehouse. A settlement moves through stages, camp, hamlet, village and town, as it gains buildings, and each stage unlocks new roles such as cook, herder, teacher and blacksmith. Food now goes through steps, wheat to flour to bread, and raw food spoils unless it is cooked or stored.

**Prove it with tests.** Two houses side by side are one settlement, and two far apart are two. A stage is never skipped. Bread cannot be made without flour, and spoiled food feeds nobody.

**Think about it.** A school costs food now and pays off when the children grow up. How would you show that delay in a plot?

**Added in January 2027.** Take these when you reach the lesson, a few at a time.

| Addition | What it means |
|---|---|
| Recipes as data | Once several things are made from other things, write one table and not code for each. The code only knows how to follow a recipe, and adding a resource means adding a row, as with the roles in Lesson 14 |
| Goal planning | A villager who wants bread reads the recipe table backwards: bread needs flour, flour needs wheat, wheat needs a harvest |

A recipe table could start like this.

| Makes | Needs | Where | Work |
|---|---|---|---|
| Flour | 2 wheat | Mill | 3 |
| Bread | 1 flour, 1 firewood | Cookhouse | 2 |
| Cloth | 2 wool | Workshop | 4 |
| Iron | 2 ore, 2 firewood | Workshop | 6 |

## Lesson 18: Law, health and belief

Give the settlement an inner life. Sickness spreads between villagers who live close together, and a healer slows it. A hungry or resentful villager may steal, the households gather to judge them, and the judgement can be a fine, a duty or exile. Mood becomes a fifth need, lifted by feasts, music and free time.

**Prove it with tests.** Sickness cannot jump to a villager with no sick neighbour. An exiled villager no longer belongs to any settlement. Mood never leaves its range.

**Think about it.** What stops an outlaw from simply walking back in?

**Added in January 2027.** Take these when you reach the lesson, a few at a time.

| Addition | What it means |
|---|---|
| Land disputes | Two claims meet and the households judge. A boundary moves, and two families like each other less |
| Moods that linger | A bad night or a failed harvest lowers mood for a while, and a low mood makes a villager slower and more likely to wander |
| Herbs | Gathered herbs are what the healer works with, using `herb_plant` and `item_herbs` |

## Lesson 19: A generated world

Stop placing tiles by hand. Generate the map from a seed, with height, warmth and wetness deciding the biome of each tile. Let rivers run downhill to the sea, let the map wrap so that walking east brings you back from the west, and give the top and bottom rows ice. Add weather, wind, temperature and soil that wears out when the same crop is grown year after year.

**Prove it with tests.** The same seed gives the same map. Every river tile has a lower or equal neighbour until it reaches the sea. Walking off the east edge arrives on the west.

**Think about it.** Your code has added and subtracted one from x and y since Lesson 3. How many places need to change for the map to wrap, and how could that be one place?

**Added in January 2027.** Take these when you reach the lesson, a few at a time.

| Addition | What it means |
|---|---|
| Soil by biome | The full version of the soil tiles from Lesson 5. Each biome decides how much soil it has, so a steppe village has a small field and a river valley a large one. Soil can be rich, poor or worn out, with `soil_rich`, `soil_poor` and `tile_fallow` |
| Rain and drought | Rain waters the fields and fills the wells, and a drought dries them out |
| The full event deck | Storm, blight, locusts, a wandering trader, a good year. No two runs are alike, but the same seed gives the same story |
| Techniques to try here | A cellular automaton for fire spreading from tile to tile, and a Markov chain for weather where tomorrow depends on today. Both are in the Algorithms table of the menu |

## Lesson 20: Territory, scouts and caves

Each tile now belongs to the nearest settlement, which draws borders. Tiles nobody has visited stay hidden until a scout explores them, and what a scout learns becomes a map that can be traded. Mountains get cave entrances that lead to a dark biome with ore and mushrooms.

**Prove it with tests.** Every reachable tile belongs to exactly one settlement. A hidden tile gives away nothing about what is on it. A villager without a torch cannot see inside a cave.

**Think about it.** Territory, nearest wheat, sickness and fog are the same algorithm in different clothes. What do they share?

**Added in January 2027.** Take these when you reach the lesson, a few at a time.

| Addition | What it means |
|---|---|
| Crystal | Something rare from the caves that is worth trading |
| Territory and household land | Territory is the settlement's version of the household land from Lesson 10, and the same neighbour check that places fences draws the borders |

## Lesson 21: Many peoples

Settlements keep a number for how much they like each other. It rises with trade and marriages and falls with jealousy and competition for the same forest. High liking makes allies who share food in winter, and low liking ends in raids, which guards and allies answer. Clans from the caves hunt and raid but do not farm, and can be fought, paid, traded with or won over. Villagers wear their region's colour and change it when they join another.

**Prove it with tests.** A raid cannot start between allies. A clan that has joined a settlement is no longer a threat to it. A villager who changes region changes colour and nothing else.

**Think about it.** Jealousy is only one number falling. Why does it still feel like a story when you watch it?

## Lesson 22: A language of their own

Villagers start without shared words. When one needs to tell another about a thing, they invent a word for it. If the listener knows the word, both keep it and drop their other words for that thing, and if not, the listener learns it. Repeat this and a settlement ends up with one word per thing, while settlements that rarely meet end up with different ones.

**Prove it with tests.** After enough conversations a settlement agrees on one word for each thing. Two isolated settlements almost never agree with each other. The more words two villagers share, the more of a message gets through.

**Think about it.** Nobody chose the winning word. Where did the decision come from?

**Added in January 2027.** The first three are the ones to do first. Together they give languages that look different, visibly grow apart, and matter.

| Addition | What it means |
|---|---|
| Sounds per region | Each region has its own small set of syllables, and new words are built from them, so you can tell where a word is from by how it looks. It uses the Markov chain |
| Drift | Each generation learns the words slightly wrong, a letter at a time, so one language slowly becomes two after a village splits |
| An understanding score | A number from how many words two villagers share and how similar the rest are. It uses edit distance, a classic algorithm for how different two words are |
| Loanwords | A village with no word for something takes its trading partner's word, so a word is the same along a trade route and different beyond it |
| Go-betweens | Children of mixed families and travelling traders know both languages, which makes the interpreter a role that settlements value |
| Writing | A settlement with a library carves its words as glyphs, with the 24 `glyph` sprites and `rune_stone` |
| Names that mean something | People and places are named in the local language |
| A family tree of languages | Work out from the words alone which languages are related, then check the tree against the real history of who split from whom |

To watch it, `bubble_talk` can show a few glyphs when two villagers speak, and the villager panel can list his words.

**Prove these with tests too.** Words from one region use only that region's syllables. Two settlements that split drift apart over generations. The understanding score is the same whichever of the two you ask.

## Lesson 23: Knowledge and history

Scholars, teachers and inventors produce knowledge, which a settlement spends on advancements along five tracks, where each advancement needs the ones before it. A library keeps knowledge when its people die, and ruins let later settlements recover what was lost. Turn the event list into a readable chronicle with named eras, and add a view where you can follow one villager, open a family tree and jump to bookmarked moments.

**Prove it with tests.** An advancement cannot be gained before the ones it depends on. A settlement without a library loses knowledge when its last elder dies. Every line in the chronicle comes from an event.

**Think about it.** If the chronicle exaggerates a little with each retelling, at what point has it stopped being history?

**Added in January 2027.** One change makes books and teaching matter: knowledge belongs to a villager, not to the village.

| Addition | What it means |
|---|---|
| Each villager knows things | A set per person: a recipe from the recipe table, a skill, where the ore is. A village can only bake bread if someone there knows how |
| Teaching | One piece of knowledge passes from one villager to another, and it takes time, like a task for two |
| Knowledge can die | When the last person who knows something dies, it is gone, unless it was taught or written down |
| Books | An object that holds one piece of knowledge. It takes long work to write, and can be stored in a library, carried, traded, burnt or found in ruins |
| Reading | Needs literacy, which is taught at the school, and the book's language. A book from another region needs a go-between |
| Copying | A hand-copied book can pick up small errors, while spoken retelling changes much more, so written knowledge stays truer than gossip |
| The chronicle has an author | The history is written by a scribe or skald inside the village, who records only what he saw or was told. Two villages can have different accounts of the same raid |

**Prove these with tests too.** A villager cannot teach what he does not know. After teaching, both know it. A settlement whose last baker dies without a pupil or a book can no longer bake. A book in an unknown language teaches nothing.

---

# Part 6: The globe

## Lesson 24: The globe

Replace the flat map with a sphere of hexagon tiles drawn in 3D, as a second view beside the Pygame window. Vormir stays a Python desktop app, so the globe is drawn with a Python 3D library and not in a browser. Pygame is 2D only, and the candidates are Panda3D, Ursina, which is a simpler layer on top of Panda3D, and raylib through `pyray`. Choose when you get here. If the sim has only ever asked the world for a tile's neighbours, the systems do not change at all.

**Prove it with tests.** The engine runs the same with no view, with the Pygame view and with the globe view. Every tile on the sphere has five or six neighbours, and exactly twelve have five. A command sent from a view takes effect on the next tick and not before.

**Think about it.** Which decision in which early lesson made this last step possible?

---

# Side quests

There are two levels. **Next** holds the handful of things closest to where I am. **Menu** holds everything else, grouped by theme. The menu is to pick from, not to finish.

## Next

| What | Where | Status |
|---|---|---|
| Step 6, the world acts on his choice | Lesson 5, six small steps | |
| A top bar, and the map moved down | Any time, and it only touches `window.py`. On the top row the farmer's head is cut off, because his sprite is 80 pixels tall on a 64-pixel tile. Move the whole map down by one named number and use the strip for `hud_topbar.png`, which is 160 wide, and 160 times 4 is 640, the width of the world. Show the food count, and later the day | |
| A map read from a text file | After Lesson 5. A file of letters, such as `g` for grass and `w` for water, that the world builds itself from. It teaches file reading and looping over text, with `water_a`, `rock`, `tree`, `pine`, `wildflowers` and `path_a` | |
| Foraging and a day rhythm | Lesson 6 | |
| Paths that wear in | After Lesson 6. Tiles walked over often turn into a path, so roads appear by themselves between field, store and house. Counting in a dictionary and a threshold, with `path_a` and `path_b` | |

## Menu

### Look and feel

| Quest | Good time | What it adds | Status |
|---|---|---|---|
| Pixel-art sprites instead of squares | After Lesson 3.5 | Loading images from `assets/sprites/`, scaling by 4 | Done |
| The farmer faces the way he walks | Any time now | A new field with a test in `farmer.py`, then one lookup in the window | |
| Varied grass with `grass_a`, `grass_b` and `grass_c` | Any time now | Picking by position, so a tile never changes its mind | |
| Pause and speed keys | After Lesson 5 | Handling input | |
| Click a villager to see a panel with name and need bars | After Lesson 5 | From pixels back to tiles. The bars are drawn in code as rectangles. From Lesson 10, the selected household's land lights up while it is selected | |
| A day and night cycle | After Lesson 6 | Blending colours | |
| Walking animation | After Lesson 6 | Frames over time, with `walk_a` and `walk_b` | |
| Sleeping in a house or by a fire | After Lesson 8 | A place as a resource | |
| Random names for villagers | After Lesson 9 | Combining lists, seeded choice, and later a Markov chain that builds names letter by letter | |
| Recolouring a sprite in code | After Lesson 21 | Working on pixels | |

### World and mechanics

| Quest | Good time | What it adds |
|---|---|---|
| Storage limits | Lesson 8 or 17 | The store has a size. What does not fit is left outside and spoils, so a great harvest becomes a problem |
| Newcomers and leavers | Lesson 9 or 12 | People arrive when the village has spare food and houses, and leave when it is hungry |
| Milestones | Lesson 12 | The village notices its own firsts, such as the first winter survived, with a line in the chronicle and a `hud_banner` on screen |
| Wear and repair | Lesson 14 | Tools and houses wear out, so a village has to keep itself up |
| Favours | Lesson 16 | Help someone build and they owe you help. A ledger of who owes whom |
| Gathered goods | Lesson 6 or 18 | Mushrooms, honey, reeds for thatch and shellfish |

### Behaviour

| Quest | Good time | What it adds |
|---|---|---|
| Villagers wander when there is nothing useful to do | Step 6e of Lesson 5 | A fifth word from `choose_action`, and a random step with a seed |
| Personal limits, scores with noise, fuzzy logic | Lesson 5 stretch | Described under Lesson 5 |
| Whims and mistakes | Lesson 6 | Described under Lesson 6 |
| Boredom | Lesson 14 | Described under Lesson 14 |
| He only knows what he has seen | Lesson 16 or 20 | Described under Lesson 16 |
| Moods that linger | Lesson 18 | Described under Lesson 18 |

### Learning

These are for practising machine learning on a world I understand completely. `choose_action(farmer, world)` is already a policy, `world.tick()` is the environment step, the four words are the actions, and staying alive is the reward. All of them need Lesson 6 first, because learning takes thousands of fast, repeatable runs without a window and something to lose.

The order to learn in has three steps, and each adds one new difficulty. First the gridworld, where the state is only a position. Then the farmer who learns when to eat, sleep and work, with the hand-written rules as the benchmark. Then two learners at once, with wolves and deer.

| Quest | Good time | What it is |
|---|---|---|
| Finding the way by trial and error | After Lesson 6 | A gridworld. He learns a route around water and rocks with no pathfinding code, and the Q-table can be printed as a map of arrows. Later, compare its step count with A* from Lesson 11, which stays the real answer |
| A farmer who learns | After Lesson 6 | Tabular Q-learning. The state is a few yes or no facts, such as hungry, tired, ripe wheat and food in store. The Q-table is a dictionary. Train over many seeded runs and compare with the rules in `decisions.py` |
| Learning by imitation | After Lesson 6 | Train a decision tree to copy `choose_action` from a log of his choices, then read the tree and compare it with the rules |
| Ant colony trails | After Lesson 6 | Villagers leave a scent on tiles that led to food, and others follow the strongest scent. The clever version of paths that wear in |
| Predict the winter | Lesson 7 | Supervised learning. Predict in autumn whether a village survives, trained on thousands of my own runs with scikit-learn. A good first step into machine learning |
| Storing for winter | Lesson 7 | How much to eat now and how much to keep. The reward arrives months later, which is the central difficulty in reinforcement learning |
| What to plant | Lesson 7 or 19 | A bandit that has to keep up as seasons and soil change |
| A village planner that learns | Lesson 8 or 17 | Where to put the next house or field, judged by how the village does afterwards |
| A watcher agent | After Lesson 8 | An agent that learns to keep a village alive, or to break it |
| Traits that evolve | Lesson 10 | Children inherit their parents' limits with small changes, so the village adapts over generations. Not reinforcement learning, but a close relative |
| Wolves and deer | Lesson 11 or 21 | The wolf learns to hunt and the deer learns to flee, each training against the other |
| Neuroevolution | Lesson 11 | Animals with a tiny neural network written in NumPy. The survivors have offspring with slightly changed brains. The most fun to watch |
| Clustering villages | Lesson 12 or 17 | Sort a hundred finished villages into types with k-means, without telling it the types |
| The storyteller | After Lesson 12 | An agent that controls weather and events to keep the village's story neither too easy nor hopeless |
| Vormir as a Gymnasium environment | After Lesson 13 | A `reset` and a `step` around the engine, so standard libraries can train on it |
| Each villager learns his own favourites | Lesson 14 | A bandit: which field or job pays off best for him |
| Traders who learn a price | Lesson 15 | Prices emerge from learning instead of a formula |
| Beliefs that update | Lesson 16 or 20 | A villager holds a probability that a field has ripe wheat and updates it with Bayes' rule |
| Scouts who seek the new | Lesson 20 | Curiosity as a reward |
| Guards who learn where to stand | Lesson 21 | Against raiders who may be learning too |
| Diplomacy that learns | Lesson 21 | When to trade, ally or raid. Also game theory, with share or cheat each winter and strategies such as tit-for-tat, and looking ahead by simulating a few seasons forward |

Reinforcement learning is the wrong tool in three situations.

| Situation | Better tool | Example |
|---|---|---|
| An exact algorithm exists | Use the algorithm | A* finds the shortest path every time |
| I want to decide the behaviour myself | Rules and tests | Law and judgement in Lesson 18 |
| I want to understand why a villager did something | Scores I can read | "Hunger scored 80" explains more than a table of numbers |

### Algorithms

The roadmap already teaches BFS and A*, flood fill, connected components, Voronoi regions, noise and dependency graphs. These are the classics it did not cover. The first three are the ones to try first.

| Algorithm | What it does in Vormir | Lesson |
|---|---|---|
| Markov chain | Weather where tomorrow depends on today, and villager names built letter by letter | 19, and the names quest |
| Stable matching (Gale and Shapley) | Pairs villagers into couples from who likes whom, so no two would rather swap | 10 or 16 |
| Goal planning | A villager who wants bread works backwards through the recipe table | 17 |
| Priority queue (heap) | The job list sorted by urgency | 9 |
| Assignment | Who takes which job so the total walking is smallest. Greedy first, then the optimal version | 9 or 14 |
| Dijkstra | Paths where mud and forest cost more than road. It sits between BFS and A* | 11 |
| Boids | Birds and herds that move as a flock from three simple rules | 11 |
| Spatial grid | "Who is near me?" without checking every villager | 11 |
| Minimum spanning tree | The cheapest road network that connects every settlement | 12 |
| Cellular automaton | Fire spreading through forest and fields, tile to tile | 19 |
| Edit distance | How different two words are | 22 |

### Craft

| Quest | Good time | What it adds |
|---|---|---|
| Type hints and a checker | Now | Mistakes such as a tuple where two numbers were expected are caught before anything runs |
| Automatic tests on GitHub | Any time | Every push runs `pytest` and shows a green or red mark |
| Claude Code as a reviewer | After Lesson 6 | Reading and judging others' code. Begin with a solid set of tests. Ask it to review one file, or to write tests that try to break your code, before you ever ask it to add a feature. Read every change before you accept it |
| Property-based tests | Lesson 6 | The computer invents hundreds of odd worlds and checks that the rules always hold |
| Profiling | Lesson 11 | Measure where the time goes before speeding anything up |

### Art

The sprite folder was checked against this roadmap on 1 January 2027, and the missing pieces were drawn the same day by `assets/generate_sprites_2027_01.py`. The sprite README lists every file.

| Drawn in January 2027 | Needed for | First needed in |
|---|---|---|
| A drinking sprite for every villager, ending in `_drink`, and `villager_male_fish` and `villager_female_fish` | Thirst and fishing | Lesson 6 |
| `item_firewood` | Warmth in winter | Lesson 7 |
| `item_planks`, `quarry` and `woodcutter_hut` with its building stages | Building costs and places to work | Lesson 8 |
| Four fence corners, `fence_gate` and `fence_gate_vertical` | Fenced fields and pens | Lesson 11 |
| `item_mushroom`, `item_thatch`, `item_clothes` and `item_bucket` | Gathered goods and warmth | Lessons 6 to 18 |
| `item_crystal` | Trade from the caves | Lesson 20 |

Only the 3D globe in Lesson 24 still has no art, because all current sprites are square 16-pixel tiles. The crops of the calendar in Lesson 7, other than wheat, are also still to draw. The need bars and the highlight on a household's land are drawn in code and need no art.

Carrying poses with food, a log and a stone exist in the plain `villagers/` set, along with working poses with an axe, a hoe and a pickaxe. The regional outfits have none of these, but each regional role already holds its own tool, so the woodcutter has an axe and the stonecutter a pick.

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