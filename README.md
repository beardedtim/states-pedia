# States-Pedia

> Want to know information about a state? Now you can!

A small Python exercise: some messy "raw data" comes in, you turn it into
clean Python objects, and then implement a couple of lookup functions.
That's it. No frameworks, no tests to fight, no dependencies to install.

## Getting Started

### Option A: with `uv` (recommended)

This project uses [uv](https://docs.astral.sh/uv/) to manage the Python
version and virtual environment, so you don't have to think about either.

1. [Install uv](https://docs.astral.sh/uv/getting-started/installation/) if
   you don't have it already:

   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. Run the program:

   ```bash
   uv run main.py
   ```

   The first time you run this, `uv` will download the exact Python version
   this project wants (see `.python-version`) and set up a `.venv/` for it.
   You don't need to `pip install` anything — check `pyproject.toml`, the
   `dependencies` list is empty. Every time after that, `uv run` just works.

### Option B: without `uv`

If you already have Python installed some other way (e.g. from
python.org, Homebrew, `pyenv`, your OS package manager), you don't need
`uv` at all. This project has zero third-party dependencies, so you can
run it directly:

```bash
python3 main.py
```

The only real requirement is **Python 3.12 or newer** (check with
`python3 --version`). If your `python3` is older than that, either install
a newer Python or just use `uv` from Option A — it'll handle getting the
right version for you without touching your system Python.

## The Problem

Open up [`main.py`](main.py). At the top there's a `State` dataclass — the
clean "model" we want to work with — and a `dict_list`, a list of plain
dictionaries meant to simulate "raw data" you might get back from some API,
database, or file. It's ugly on purpose: that's what real data usually looks
like before you shape it into something your code can reason about.

There's already a `map_dict_to_state` function that converts one of those
raw dictionaries into a `State` object, and `main()` already uses it to
build `states: list[State]`.

Your job is to implement two functions, both of which currently just
raise `NotImplementedError`:

```python
def get_bordering_states(stateId: str, states: list[State]) -> list[State]:
    raise NotImplementedError("Need to implement this")

def get_fun_facts(stateId: str, states: list[State]) -> list[str]:
    raise NotImplementedError("Need to implement this")
```

- **`get_fun_facts`** — given a state's abbreviation (its `abbr`, e.g. `"TN"`)
  and the list of all states, return that state's list of fun facts.
- **`get_bordering_states`** — given a state's abbreviation and the list of
  all states, return the actual `State` objects for everything it borders
  (each `State` only stores its neighbors' *abbreviations* — you have to go
  look them up).

Once those two work, there's a bonus line waiting in `main()`:

```python
fun_facts_about_bordering_states = [] # implement this as well!
```

See if you can combine your two functions to fill in the fun facts for
every state that borders your target state.

A few things worth thinking about as you go, since they're the kind of
questions that separate a "works once" solution from a solid one:

- What should happen if someone passes in a `stateId` that doesn't exist?
- You're given a `list[State]` — is scanning the whole list every time the
  best way to look something up, especially if this list got a lot bigger?
- Try not to touch `map_dict_to_state` or the shape of `dict_list` — the
  challenge is in the two functions above, not the parsing.

## This Is Basically a Coding Interview

If this feels a little like a technical interview question, that's
intentional — it's built the same way most are:

- You're dropped into **someone else's code**, not a blank file. Part of the
  task is just reading and understanding what's already there before you
  touch anything.
- The interfaces are already decided for you (function names, parameter
  types, return types). You're filling in behavior, not designing the
  whole thing from scratch.
- There's a "make it work" version and a "wait, but what about..." version.
  Getting `get_fun_facts` to return the right list for `"TN"` is the easy
  part. Handling a state ID that doesn't exist, or thinking about *how*
  you look things up, is the part interviewers actually care about.
- Small, deliberate constraints (only implement these two functions, don't
  change the data shape) mirror how real interview prompts try to keep you
  focused instead of gold-plating something nobody asked for.

Don't worry about picking the "perfect" approach on your first try. Get
something working end to end, run it, see what it prints, then go back and
ask yourself if there's a cleaner or faster way to do it.

## Branches

This repo has a couple of other branches. They're solutions — try to solve
it yourself on `main` first, but if you get stuck or just want to compare
notes once you're done, take a look:

- `my-solution` — a straightforward solution that searches through the
  `list[State]` to find a match.
- `different-data-structure` — the same problem solved with a different
  data structure (a dictionary keyed by abbreviation instead of a list),
  which changes how the lookups work. Worth comparing after you've got
  your own version running — it's a good example of how the data
  structure you pick affects the rest of your code.
