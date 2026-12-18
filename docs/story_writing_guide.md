# Writing stories: a guide for writers

You don't need to code. A story is one plain-text file in the `stories/`
folder. You write the cards (the events players vote on), say which card
follows which, and the game does the rest. Before you start, read
`lore_for_card_writers.md`: it says how each part of the world is written.

## Start from the template

1. Open `stories/_example_story.yaml`. It is a whole three-card story with
   notes in every part.
2. Copy it into `stories/` with a new name, such as `the_lost_dog.yaml`.
   Files whose names start with `_` are never loaded into the game.
3. Change the story's name on the first line, then change the cards.
4. Save. The automatic checks read every file and tell you what is wrong,
   with the file name and the card, and a story with mistakes is not accepted.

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

```yaml
effects: { happiness: +M, stress: -S }
failure_effects: { health: -L }     # what a failure does instead of the reward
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

## When the checks complain

Each problem names the file, the card and what to fix:

- `stories/the_lost_dog.yaml, card 2 'found': needs 'text'`: a field is missing.
- `unknown outcome 'sucess'`: a typo in an outcome name.
- `'title' is written twice in the same place`: a field appears twice in
  one card.
- `unknown event 'poster'`: `after` or `happened` names a card that
  doesn't exist. Check the id.
- `needs a text for success`: an option is missing one of its six outcomes.
