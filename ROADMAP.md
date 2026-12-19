# Vormir: roadmap

Vormir is a small village that runs itself. Villagers farm, build houses, raise families and try to survive the winter, and you watch. The village is the fun part, but the goal is to become a better programmer, so every stage teaches something specific.

## How to use this file

Write the code yourself, one test at a time. Try for 20 to 30 minutes before asking for a hint, and ask for a hint before a solution. Commit after every lesson and update the status table below.

To continue in a new chat, paste this whole file together with the code you are working on and this message:

> I'm building Vormir to practice python. You are my tutor. Guide me with small hints and examples from a different topic, such as candles, and don't show me the finished solution. Review my code when I paste it. I'm on the lesson marked "Now" in the status table.

## Status

| Lesson | You build | You learn | Status |
|---|---|---|---|
| 1 | Wheat that grows | Classes, state, testing | Done |
| 2 | A world drawn as text | Dictionaries, nested loops | Done |
| 2.5 | A Pygame window | Pixels, reusing a pattern | Done |
| 3 | A farmer who walks | Coordinates, `if`/`elif` | **Now** |
| 3.5 | The farmer in the window | Connecting objects | |
| 4 | Harvesting, and tasks with progress | Modelling work over time | |
| 5 | Hunger, tiredness and choices | Decision logic | |
| 6 | 100 days of survival | Time, balance, randomness | |
| 7 | Seasons and winter | Balancing, plotting results | |
| 8 | Wood and houses | Multi-step projects | |
| 9 | A second villager | Sharing work, conflicts | |
| 10 | Families and generations | Relationships, saving data | |
| 11 | Animals | Composition, pathfinding | |
| 12 | Neighbouring villages | Graphs, trade, emergence | |

## The files

| File | Its one job |
|---|---|
| `village/crops.py` | How one plant grows |
| `village/world.py` | What exists and where, and what happens each tick |
| `village/farmer.py` | Who the farmer is and how he moves |
| `village/render.py` | Draws the world as text |
| `village/window.py` | Draws the world in Pygame |
| `village/main.py` | Runs the text version |
| `village/test_*.py` | Prove that each part works |

**The most important rule:** the simulation never knows how it is drawn. `world.py`, `crops.py` and `farmer.py` must never import Pygame. That is why you could add a window without changing the world.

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

# Side quests

| Quest | Good time | What it adds |
|---|---|---|
| Pixel-art sprites instead of squares | After Lesson 3.5 | Loading images, sprite sheets |
| Pause and speed keys | After Lesson 5 | Handling input |
| Click a villager to see their needs | After Lesson 5 | From pixels back to tiles |
| A day and night cycle | After Lesson 6 | Blending colours |
| Claude Code as a reviewer | After Lesson 6 | Reading and judging others' code |

For the last one, begin with a solid set of tests. Ask it to review one file, or to write tests that try to break your code, before you ever ask it to add a feature. Read every change before you accept it.

# Notebook

Write a line or two after each lesson: what was hard, and what finally made it click. In a few months, this will be the most useful part of the file.

| Lesson | What I learned |
|---|---|
| 1 | |
| 2 | |
| 2.5 | |
