# Writing stories: a guide for writers

You don't need to code. A story is one plain-text file in the `stories/`
folder. You write the cards (the events players vote on), say which card
follows which, and the game does the rest. Before you start, read
`lore_for_card_writers.md`: it says how each part of the world is written.

## Start from the template

1. Open `stories/_example_story.yaml`. It is a whole three-card story with
   notes in every part.
2. Make your own copy of it with the new-story tool:
   `python -m writer_tools.new_story the_lost_dog`. That creates
   `stories/_the_lost_dog.yaml`. The underscore makes it a **draft**: the game
   ignores it, so half-finished work can never be played by accident.
3. Change the cards. Check as you go (see "The tools" below).
4. When it's ready, rename the file to remove the underscore
   (`stories/the_lost_dog.yaml`). From then on the automatic checks read it
   and a story with mistakes is not accepted.

## The shape of a file

```yaml
story: the_lost_dog          # lower case, underscores, no spaces
cards:
  - id: poster               # short name for this card
    title: A Poster on the Lamppost
    text: |
      The description players read.

      A blank line starts a new paragraph.
    options:
      - label: Look for the dog
        description: One line under the button.
        outcomes:
          critical_failure: ...
          failure: ...
          mild_failure: ...
          mild_success: ...
          success: ...
          critical_success: ...
```

Things to know about the format:

- **Indent with spaces, never tabs.** Items in a list start with `- `.
- **A colon followed by a space starts a new field.** If a sentence has
  `: ` in it, put the whole text in quotes, or use a `|` block like `text` does.
- **Text that starts with `{`, `[`, `'`, `"` or `*` needs double quotes round
  it**: `description: "{partner} laughs."`
- **Every option has all six outcome texts.** The dice decide which one
  players read: a natural 1 is `critical_failure`, a natural 20 is
  `critical_success`, and the rest depend on the roll and the character.
  A mild result is half a win or half a loss, so write it that way.
- **Ids are short.** The game puts the story's name in front
  (`poster` becomes `the_lost_dog_poster`). Never rename an id once the card
  has been played: the game remembers it.
- **Everything else is the same as the card reference in `events/__init__.py`.**
  The fields `effects`, `checks`, `sets`, `weight`, `stages`, `once`,
  `followup`... work the same way. The three differences: `text` instead of
  `description` on a card, `when` instead of `conditions`, and the six
  outcome texts go under `outcomes`.

## Sizes

Effects use sizes, not numbers: `XS`, `S`, `M`, `L`, `XL`, `XXL`.
`happiness: +M` is a medium boost, `money: -S` a small cost. Bad changes
(money spent, stress added) always happen. Good ones are the reward for a
success, and a failure takes some away. For a one-off wild amount use a plain
number (`money: 5000`).

If an outcome says the character gets a bill or a fine, or has something
broken or taken, give it `money_lost` for that result. If it says they are\npaid, tipped or find money, give it `money_gained`.

If an outcome talks about the character's boss or job, only show it to
people with a job: put `when: { flags: [has_job] }` on the card or
option, or add other words for people without one:
`text_variants: [{ conditions: { flags: [-has_job] }, failure: Words without a boss. }]`. If they
get into trouble at work, give it `performance_lost` for that result.
If an outcome leaves the neighbours (or another faction) clearly pleased or
annoyed, give it `standing` for that result: 1 for most, 2 for the whole street.
Earning money isn't the same as having a job: a card that gives someone a job
sets `flags: [has_job]` as well as the `income`.

```yaml
effects: { happiness: +M, stress: -S }
failure_effects: { health: -L }     # what a failure does instead of the reward
money_lost: { critical_failure: -S }  # a bill or breakage, on that result only
money_gained: { success: +S }         # a tip or prize, on that result only
performance_lost: { critical_failure: -M }  # trouble at work (only with a job)
standing: { failure: { neighbours: -1 } }   # the neighbours are annoyed, on that result only
checks: { intelligence: 1 }         # 1: a high stat helps; -1: a low one helps
difficulty: hard                    # easy, normal or hard
```

## Chains: one card leads to the next

Add `after` to the **later** card. You never change the earlier one.

```yaml
  - id: thank_you
    title: A Thank You Note
    text: ...
    after:
      event: found              # a card of this story, by its short id
      option: hand_in           # optional: which option was picked
      outcome: win              # optional: how it went
      in_days: 2                # optional: days later (default 1); [1, 3] is a random wait
```

- `outcome` can be `win` (any success), `big_win` (a high or extreme
  success), `loss`, `big_loss` or `any`. For one exact result use its
  text name: `success`, `mild_failure`, `critical_success`...
- `option` is the option's `key`. Give an option a `key: hand_in` if you want
  to be able to reword its label later; otherwise the key is the label in
  lower case with underscores (`Hand it in` is `hand_in`).
- **Branching:** write several cards that follow the same card with different
  `option` or `outcome`. Each is booked only when its own thing happened.
- **Several starting points:** make `after` a list of these entries.
- A card with `after` never turns up on its own; it only comes when booked.

To follow a card from another story, or a game card, give its full id.

## Cards that need something in the past

`when` says who the card can happen to. Everything listed must be true.
(Ages go beside it, not inside it: `stages: [adult]` on the card itself.
The stages are `teen`, `young_adult`, `adult` and `senior`.)

```yaml
    when:
      money: { min: 50 }                      # or max
      flags: [has_green_umbrella, -famous]    # has this note, doesn't have that one
      partner: dating                         # single, dating or married
      happened:                               # earlier cards this life
        - { event: found, option: keep_it, outcome: win }
      not_happened:
        - { event: thank_you }
```

`happened` and `not_happened` look back over the **current life only**; a
new life starts clean. You can also put `when` on a single option, to offer it
only to some characters. Keep at least two options with no condition and no
money cost, so every poll has a choice everyone can make.

## Choices that say who they are

If an option is plainly honest, shifty, kind or selfish, say so with
`conduct`. It counts whatever the roll, and after a few of the same kind the
character is known for it (see the player guide).

```yaml
        conduct: honest
```

## Flags: notes the game remembers

A flag is a short name the game keeps for the life: `has_green_umbrella`.
You make one with `sets` on an option (it happens on a success) or
`failure_sets` (on a failure), and test it in `when`. A minus takes it away.

```yaml
        sets: { flags: [has_green_umbrella] }
        failure_sets: { flags: [-has_green_umbrella] }
```

For simple "did they do X?" questions you don't need a flag: use `happened`.
Use a flag when several different cards should all leave the same note.

## Names in the text

`{name}` is the character. `{partner}`, `{child}`, `{pet}`, `{friend}`,
`{rival}`, `{neighbour}`, `{mentor}` and `{ex}` fill in the person, so the card
must say they exist (for example `when: { partner: dating }`). If nobody fits,
the game reads "your partner", "your pet"...

## Writing style

British English, short and friendly, funny without being cruel. Small and
petty beats grand and dark. Never explain the strange things.

## The tools

Run these from the project folder (the one with `stories` in it). They work on
drafts too.

| What you want | Type |
|---|---|
| Start a new story | `python -m writer_tools.new_story the_lost_dog` |
| Check your file | `python -m writer_tools.check_story stories/_the_lost_dog.yaml` |
| See your story as a diagram | `python -m writer_tools.story_map stories/_the_lost_dog.yaml --out map.md` |
| Look for a flag | `python -m writer_tools.flags umbrella`, or browse the `docs/flags/` folder |
| Play your story, card by card | `python playtest.py --story the_lost_dog --path "1:win, 2:loss"` |

**The checker** says what's wrong in plain words and suggests fixes for typos
("unknown stat 'socail'. Did you mean 'social'?"). It reports three kinds of
thing: *errors* (fix these), *warnings* (probably a mistake: a card nothing
leads to, a flag nobody gives, a card that needs a flag its branch never
sets) and *notes* (a branch where the story ends, which may be what you want).

**The diagram** is Mermaid. Open `map.md` on GitHub, or paste its contents into
a GitHub comment, and it shows as a picture. Under it, a table lists what
follows each option on a win and on a loss, so gaps are easy to see.

**The flag search** shows, for any flag, which cards give it, take it away, need
it or refuse it, and which file of `docs/flags/` lists it. Look before inventing
a new flag. The `docs/flags/` folder holds the same information for every flag,
one file per concept: `heist.md` has the heist's flags, `moods.md` the moods, and
your own story's flags get a file of their own. The files are rewritten by
`python -m writer_tools.flags_doc`, so rerun that after adding a flag.

**Playing your story** runs just your cards, one after another, so you can read
each branch as players will. `--path` picks an option at each card: the
option's number, then after a colon `win`, `loss` or a dice number from 1 to 20.
`"1:win, 2:loss"` means "pick option 1 and win, then pick option 2 and lose".
Add `--set` to change the character first, because a card can only happen to
someone it fits: `--set age=25 --set partner=dating --set flags=has_dog`.
If a card can't happen to the character, it says why. Add `--seed 5` to get
the same dice every time.

## When the checks complain

Each problem names the file, the card and what to fix:

- `stories/the_lost_dog.yaml, card 2 'found': needs 'text'`: a field is missing.
- `unknown outcome 'sucess'`: a typo in an outcome name.
- `'title' is written twice in the same place`: a field appears twice in
  one card.
- `unknown event 'poster'`: `after` or `happened` names a card that
  doesn't exist. Check the id.
- `needs a text for success`: an option is missing one of its six outcomes.
- `can't be read as YAML`: usually indentation, or text that needs quotes.
  The message gives the line number.
