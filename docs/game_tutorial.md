# How to Play: the Shared Life

Everyone in the Discord channel shares one character. Each poll is one
day of their life: an event happens, you all vote on what they do, and a
20-sided dice decides how it goes. Choices change their stats, their
relationships, their personality and sometimes what they *are*. When
they die, the community picks their epitaph and a new life begins.

This guide explains every rule in the game. You don't need to know any
of it to play (just press a button!), but it helps you make smarter
choices.

---

## Contents

1. [Getting started](#1-getting-started)
2. [A day, step by step](#2-a-day-step-by-step)
3. [Voting](#3-voting)
4. [The dice and the odds](#4-the-dice-and-the-odds)
5. [What a result does](#5-what-a-result-does)
6. [The stats](#6-the-stats)
7. [Everyday life: what happens every night](#7-everyday-life-what-happens-every-night)
8. [Money, work, home and debt](#8-money-work-home-and-debt)
9. [Growing up and growing old](#9-growing-up-and-growing-old)
10. [Personality](#10-personality)
11. [Love, family and pets](#11-love-family-and-pets)
12. [Depression](#12-depression)
13. [Stress meltdowns](#13-stress-meltdowns)
14. [Moods](#14-moods)
15. [Wants and fears](#15-wants-and-fears)
16. [The recurring cast](#16-the-recurring-cast)
17. [Factions](#17-factions)
18. [Traits and items](#18-traits-and-items)
19. [Mutations](#19-mutations)
20. [The shop and activities](#20-the-shop-and-activities)
21. [Forms: werewolves, vampires, ghosts, gnomes and more](#21-forms-werewolves-vampires-ghosts-gnomes-and-more)
22. [Away from home](#22-away-from-home)
23. [When things collide: crossovers and reactions](#23-when-things-collide-crossovers-and-reactions)
24. [Which events turn up](#24-which-events-turn-up)
25. [Omens, seasons and crazy days](#25-omens-seasons-and-crazy-days)
26. [Community tokens: vetoes and lucky rerolls](#26-community-tokens-vetoes-and-lucky-rerolls)
27. [Personal tokens, favour, blessings, curses and hexes](#27-personal-tokens-favour-blessings-curses-and-hexes)
28. [Death, epitaphs and the next life](#28-death-epitaphs-and-the-next-life)
29. [Achievements and score](#29-achievements-and-score)
30. [Commands](#30-commands)
31. [Quick tips](#31-quick-tips)

---

## 1. Getting started

An admin runs `/start` in the channel to begin. From then on the bot
posts polls by itself. Your character starts as:

| | |
|---|---|
| Age | 16 (a teen) |
| Happiness, fitness, intelligence, social | 50 |
| Academics, job performance | 50 when they apply (see below) |
| Health | 100 |
| Stress | 20 |
| Money | 50, no job, living with their parents |
| Personality | rolled at random (see [Personality](#10-personality)) |

Use `/status` at any time to see how they're doing.

---

## 2. A day, step by step

1. **The poll opens.** The bot draws an event (a job interview, a
   suspicious toaster, a vampire at the door...) and posts it with its
   options as buttons. Each button shows the chance it works. The poll
   also shows the character's current want and fear, and the meltdown
   risk when stress is high. A mutant may get an extra 🧬 option.
2. **Everyone votes.** Press a button. You can change your vote until
   the poll closes.
3. **The poll closes** at the next change-over time. The option with
   the most votes wins (see [Voting](#3-voting) for votes that count
   less, ties and the possessed voter).
4. **The dice is rolled** for the winning option, and the result is
   posted: what happened, how the stats changed and why.
5. **The night passes.** Wages come in, rent goes out, health
   recovers, stats settle, family life does its thing (see
   [Everyday life](#7-everyday-life-what-happens-every-night)).
6. **A new day begins** and the next poll opens straight away.

If nobody votes, the day still passes, but nothing is decided.

### How often polls happen

An admin sets the pace with `/pace`:

| Pace | Polls close at |
|---|---|
| 1 a day | 01:00 |
| 2 a day (default) | 01:00 and 13:00 |
| 3 a day | 09:00, 13:00 and 19:00 |

On a [crazy day](#crazy-days) there's a new poll every two hours.

---

### Who is telling this life? 📖

On the first day of a new life the channel votes on a storyteller. They
stay for the whole life and decide how much trouble turns up: meltdowns,
ambushes, freak accidents, spreading disasters and everyday bad luck.

| Storyteller | What they do |
|---|---|
| **The Town Clerk** (an ordinary life) | The usual amount of trouble |
| **Aunt Marjorie** (a gentle life) | Half as much trouble |
| **A Man With a Kazoo** (utter chaos) | Nearly twice as much, and stranger things |
| **The Lighthouse Keeper** (a slow burn) | Half until 30, usual until 50, nearly twice after |

---

## 3. Voting

How you vote matters, not just what you vote for.

| Situation | Effect on the roll |
|---|---|
| **Everyone agrees** (3+ voters, all for the same option) | +1 |
| **The community is torn** (the runner-up got at least 80% of the winner's votes, or a tie) | −1 |
| **Turnout streak**: 3 days or more in a row with at least 3 voters | +1 |

The turnout streak also earns [community tokens](#26-community-tokens-vetoes-and-lucky-rerolls).

### Not every vote counts the same

The character has feelings about each player (their **favour**, see
[personal tokens](#27-personal-tokens-favour-blessings-curses-and-hexes)):

- A player the character is **wary of or worse** (favour −3 or lower)
  has their vote counted as **half** a vote.
- A tie goes to an option that a **favoured** player (favour 3 or more)
  voted for. Otherwise ties are settled at random.
- A player using their **📣 loud voice** has their vote counted twice
  that day, and another player can **mute** or **swap** your vote with
  a hex (see [personal tokens](#27-personal-tokens-favour-blessings-curses-and-hexes)).

### The possessed voter

When a poll with at least 3 voters closes, there's a **50% chance** one
voter is secretly possessed: their vote flips to the opposite option
(A becomes the last option, B the one before it, and so on; a vote in
the middle goes to a random other option). The results reveal who it
was and whether it changed the outcome. Players the character dislikes
are three times as likely to be possessed, and a player who
**exorcised** themselves that day can't be possessed at all. Another
player can also possess you on purpose with a **hex**. Your own voter
stats still count the vote you really made.

### Special options

- **🎲 Let fate decide**: turns up on about a quarter of polls. If it
  wins, one of the other options is picked at random, and fate adds
  **+2** to its roll.
- **Veto this event** (red): only there when the community has a
  token. See [tokens](#26-community-tokens-vetoes-and-lucky-rerolls).
- **🍀 Lucky token**: a separate button, also only there with a token.

### Voices in their head 💭

Now and then something in the character butts in under a poll: their
Academics, their Stress, a cheerful mood, the side of them that loves to
spend. A voice only speaks when it's strong (very fit, very stressed,
skint, gloomy and so on). Some of them really do read the options well.
Some are confidently wrong. Some just talk. Each voice is always the
same sort, so you can learn who to listen to. Voices never change the
dice.

### Shut doors 🔒

Sometimes a poll shows one choice crossed out, with what it would take:
a higher stat, more money, a job, something from the shop, or a faction
that likes the character more. You can't vote for it. It's there so you
know what to work towards. Some choices stay completely hidden.

### No-vote nights

Some events take the choice away from you. On a werewolf's full moon,
for example, there are no buttons: an option is picked at random.

### High-stakes Saturdays 🔥

The first poll posted every **Saturday** is the week's big decision.
Whatever the chosen option does to the stats counts **double**, good
and bad: twice the reward, twice the cost, twice the damage on a
failure. The poll says so when it opens, and so do the results.

### Predictions 🔮

While a poll is open, anyone can use `/predict` to guess how the roll
will go: a success, a failure, a natural 20 or a natural 1. Only you
see your guess, and you can change it until the poll closes.

- A right **success** or **failure** counts as 2 interactions towards
  your next [personal token](#27-personal-tokens-favour-blessings-curses-and-hexes).
- A right **natural 20** or **natural 1** gives you a personal token
  straight away (up to the usual maximum).

The results name everyone who guessed right.

### Blame

If a ☠️ deadly option kills the character, the bot posts the list of
everyone who voted for it, right after the death. Choose wisely.

---

## 4. The dice and the odds

Every decision rolls a **D20** (a number from 1 to 20). Bonuses and
penalties (the "modifier") are added, and the total decides the result:

| Roll + modifier | Result |
|---|---|
| A natural **1** (whatever the modifier) | 💀 **Extreme failure** |
| 2 to 6 | High failure |
| 7 to 10 | Mild failure |
| 11 to 14 | Mild success |
| 15 to 19 | High success |
| A natural **20** (whatever the modifier) | 🌟 **Extreme success** |

Only the dice itself can give an extreme result: a huge bonus can never
turn a 19 into an extreme success, and a huge penalty never turns a 2
into an extreme failure. A natural 1 always fails and a natural 20
always succeeds.

The percentage on each poll option is the chance of getting at least a
mild success, with everything below already counted.

### Where the modifier comes from

**The stats the option checks.** Each option tests one or more stats
(a fight checks health, a pub quiz checks intelligence). Every 15
points above 50 is +1, every 15 below is −1, so a stat of 80 gives +2
and a stat of 20 gives −2. Money counts differently:

| Money | Modifier |
|---|---|
| in debt | −3 |
| 0–19 | −2 |
| 20–49 | −1 |
| 50–149 | 0 |
| 150–299 | +1 |
| 300–599 | +2 |
| 600 or more | +3 |

Some options work *against* a stat (being rich can make a
"blend in" option harder).

**The option's difficulty.**

| Difficulty | Roll | Rewards |
|---|---|---|
| Easy | +3 | ×0.75 |
| Normal | 0 | ×1 |
| Hard | −3 | ×1.5 |

**The character's state.**

| State | Modifier |
|---|---|
| Stress 80 or more: overwhelmed | −2 |
| Health 25 or less: poor health | −2 |
| Happiness 20 or less: feeling low | −1 |
| Happiness 80 or more: in high spirits | +1 |
| Depressed | −2 (instead of "feeling low"; not on depression events) |
| Depressed, with the man in the bunny suit around | −1 on depression events |
| Fitness 70+, on options that check health | +1 |
| Fitness 25 or less, on options that check health | −1 |

**Momentum.**

- 🔥 **On a roll**: after 4 high (or extreme) successes in a row, +1 to
  every roll until the streak breaks.
- 🌧️ **In a slump**: after 2 failures in a row, −1 to every roll until
  something works.
- A mild success ends either streak.

**Practice.** Picking something the character has picked before in this
life gets **+2** if it failed last time (they learnt from it), or **+1** if
it worked.

**People.** On a card that features someone from the
[recurring cast](#16-the-recurring-cast), how they feel about the
character counts: half their opinion, rounded towards zero (a sworn
enemy is −2, someone who would die for you +2).

**Everything else**: personality, traits and items, moods, blessings
and curses, mutations, the character's form, how well they get on with
their partner, [crossovers](#crossovers) (two things meeting, like a
werewolf and the pets), the day's omen, the community's vote and
fate's blessing.

### The cap

All of that together is kept between **−5 and +5**. Two things ignore
the cap and are added on top: **wild omens** (marked ⚡) and the
penalty for **juggling partners**.

---

## 5. What a result does

Each option has **costs** and **rewards**.

- **Costs** (money spent, stress, injuries) always happen, whatever the
  dice says. You pay for the concert ticket even if the night is a
  disaster.
- **Bills and breakages**: when the story of a result says you are
  charged, fined or billed, or something of yours is broken or taken, you
  lose money on that result, from 5 to 50 (1.5 times that from age 25).
  It doesn't matter whether you could afford it.
- **Tips, prizes and sales**: when the story of a result says you are
  paid, tipped, refunded or find money, you get it on that result.
- **Rewards** (the good bits) depend on the roll:

| Result | Rewards |
|---|---|
| Extreme success | ×1.5 |
| High success | ×1 |
| Mild success | ×0.5 |
| Mild failure | lost, and half of them turn into a penalty |
| High failure | lost, and three quarters turn into a penalty |
| Extreme failure | lost, and all of them turn into a penalty |

Some options have their own failure outcomes instead (a botched
operation hurts in its own way); those hit ×0.5, ×1 and ×1.5 for mild,
high and extreme failures. Many of these hit much harder: a plain
failure can cost 15 to 30 health, stress or happiness. Some have wild extras on a natural 20 or 1:
the lottery jackpot, the day everything goes wrong at once. About 120 events
hide a jackpot on a natural 20, mostly 150 to 1,500 money and now and then
thousands, or a huge lift to one stat. On a natural 1
they are common and they hurt: on top of the usual penalty, an option can
take 15 to 40 points off a stat or 40 to 250 money, and the very worst set
one outright (stress straight to 100, or every penny gone).

Difficulty multiplies what's at stake: a hard option pays 1.5× more
on success, and loses 1.5× more on a plain failure.

Results can also change the character's life: get a job or lose one,
move house, start dating, break up, have a child, adopt a pet, gain a
trait, turn into a vampire, and so on. Some of these only happen on a
success, and some only on a failure.

### Deadly options

Options marked ☠️ can kill. They only do it on an **extreme failure**
(a natural 1, a 5% chance), but then the life is over. About one event
in seven (15%) has a deadly option, so look before you vote.

### Follow-ups

Some results start a story: the bot remembers and brings a follow-up
event a few days later (the exam after the course, the date after the
phone number). A follow-up that is due always comes before any other
event. If it can't happen yet (wrong age, say), it waits up to a week
and is then forgotten.

**Everyday things come back.** Hundreds of ordinary events have a sequel
that only happens if a particular choice on them went well, or went badly.
Some choices lead somewhere either way, with a different sequel for each, and
some of those sequels have a part three, so one everyday decision can run
three events deep. Each turns up a few days later, at most once a life, and
steps aside if something bigger is due that day.

**Branching stories.** Many sequels depend on both your pick and the roll.
A library book, a tub in the freezer, a column of geese, the Good Towel or
a racing pigeon can each come back in different ways, and some of those
sequels lead to another.

### The past comes back

The game remembers what the character did, for the whole of that life:
which choice the channel made and how the dice fell. It can turn up
again in three ways:

- **A later event**, days or even weeks afterwards: the goat you hid in
  a cupboard, a neighbour you crossed, the next chapter of a story.
  Winning and failing often lead to different ones. Even small, silly
  days can have a sequel: let a wedding cake run away and see.
- **Different words** on a later result. Someone recognises the
  character, or an old skill (or old disaster) gets a mention. The
  numbers are the same.
- **An extra choice** that is only there because of the past: a
  language picked up abroad, a licence, a friend made, an item kept.

So it's worth remembering what the character has been up to. A new life
starts with a clean slate.

The bot tells you when a choice matters:

- **🧵 Because of an earlier choice**, on a poll: the day, the event and
  the pick that led to today's event.
- **⚖️ under an option**: the one or two things about the character that
  sway the roll most, good or bad.
- **🔓 Only possible because of...**, under an option: the earlier choice
  that opened it.
- **📌 Counts for something however it goes**, under an option: picking it
  changes something by itself, even if the roll fails.
- **🐘 Could come back later**, under an option: at least one of its
  results can lead to something. It never says what, or which.
- **🐘 To be continued**, on a result: this one will matter later. It
  never says how.
- **⚖️ Without … this would have failed** (or worked), on a result: the
  one bonus or penalty that tipped the roll. When it isn't there, the
  dice alone decided.
- **🧭 The choices that shaped this life**: up to six turning points and
  what came of each. They're in `/story` at any time, and on the
  character's death notice.

Big changes (a mutation, depression, a new form...) can also bring a
[reaction](#reactions) the next day: someone close to the character
turns up with something to say about it.

### Chases 🏃

Some events dangle something shiny: a golden idol at the museum, the
bingo hall's rollover jackpot, a glowing egg at a farm. Grab it and
you get a big pile of money, and someone comes after you. Grab it and
**fail**, and they still come after you, with nothing in your pockets.

- **The next poll is the chase**: a rolling boulder, forty pensioners
  on mobility scooters, or Bertha the giant hen. You can't veto a
  chase or use a lucky reroll.
- **Run or hide**: success and you've got away. Failure hurts, and the
  chase goes on to a **last stand** the poll after.
- **Give it back** at any point, or pay for the trouble if you never
  got it: it costs money (and some dignity),
  but the chase ends there.
- **The last stand** ends it either way. The boldest choices are
  deadly on a natural 1 and hurt badly on a failure; surviving one of
  them without giving the loot back earns **Got Away With It**.

---

## 6. The stats

| Stat | Range | What it's for |
|---|---|---|
| 😊 Happiness | 0–100 | Mood. High is a bonus to rolls, very low is a penalty and harms health; long low spells lead to depression |
| ❤️ Health | 0–100 | At 0 the character dies. Recovers a little each night |
| 💪 Fitness | 0–100 | Bonus on physical rolls and faster healing when high; fades without training |
| 🧠 Intelligence | 0–100 | Clever choices, and better wages |
| 🎓 Academics | 0–100 | How school or college is going. Only there for teens and for young adults without a job; exams and homework move it |
| 💼 Job performance | 0–100 | How the character is doing at work. Only there while they have a job |
| 👥 Social | 0–100 | Friends soften bad days; low social means loneliness |
| 💰 Money | no limit | Pays for things; can go negative (debt) |
| 😰 Stress | 0–100 | Lower is better. 80+ hurts rolls and health, and can kill |

**Academics and job performance come and go.** Academics is there for
teens, and for young adults until they take a job (college). After
school it stays as the character's **qualifications**: it stops
drifting, you only see it if it's not 50, courses can still raise it,
and it still counts in job interviews and on pay (below). Job
performance is there whenever the character has a job. Without a job you
don't see it, cards can't change it and it doesn't count on rolls; a new
job starts it again at 50.

**Trouble at work only happens to people with jobs.** Money coming in
isn't enough: a side business or a lodger pays, but isn't a job. Cards set at work
only turn up if the character has one, and a story that brings in a boss
tells it differently to someone without. Oversleeping, being shamed in
front of colleagues and the like also costs **job performance**.

Effects on cards come in sizes. For most stats: XS 3, S 5, M 7, L 10,
XL 15, XXL 25. For money: XS 5, S 10, M 15, L 25, XL 50, XXL 100, and
from age 25 money amounts are 1.5× bigger.

---

## 7. Everyday life: what happens every night

After the day's decision, these happen in order and are listed in the
results post:

**Work and home**

- Wages, if they have a job, plus or minus the intelligence, academics,
  job performance and personality bonuses (see [Money](#8-money-work-home-and-debt))
- Rent and bills: nothing with parents, 5 a day in a shared flat, 9 a
  day in their own place
- Treats and lifestyle: money above 100 is slowly spent (2% of
  the extra each day), so savings level off
- Debt worries (see [Debt](#debt))
- A job adds +1 stress a day

**Family**

| | Every day |
|---|---|
| Dating | +1 happiness, −1 money |
| Married | +1 happiness |
| How well you get on with your partner | see [Compatibility](#compatibility) |
| Each lover | +1 happiness, −1 money (and stress, if secret) |
| Children at home (until the character is 55) | −1 money each, +1 stress each (at most +2), +1 happiness |
| Grown-up children (55+) | +1 happiness, from their visits |
| Pets | −1 money each, −1 stress |

**Items** with running costs or daily joys (see [Traits and items](#18-traits-and-items)).

**Health**

- Stress 80 or more: −3 health ("stress is taking its toll")
- Otherwise, happiness 10 or less: −2 health ("not looking after yourself")
- Otherwise: +2 health ("rest and recovery"), +3 if fitness is 70+,
  up to the maximum for their age
- Health above the age maximum slips by 1 a day

**Friends**

- Social 70+ on a bad day (happiness 35 or less, or stress 60+):
  "friends cheer you up", +2 happiness and −2 stress
- Social under 25: "lonely", −1 happiness (shy people feel it less,
  outgoing people more)

**Stats settle back.** Happiness, social, intelligence, academics, job performance and fitness drift
towards 50, and stress towards 30. The pull is gentle when a stat is
close to normal (so good choices last) and stronger when it's far away
(so nothing stays extreme for ever). Personality and depression move
where "normal" is. Fitness above normal also loses an extra point every
third day: you have to keep training.

**Lasting marks ⚓.** What you keep choosing changes who the character is.
The game counts what your choices at polls, the shop and activities do to
happiness, social, intelligence, fitness and stress, and compares it with
an ordinary day. Go well above or below ordinary for long enough and that
stat's "normal" moves 5 that way for the rest of the life. Someone who
keeps training might settle at fitness 65 instead of 50, and a gloomy run
of choices leaves happiness settling lower. It can move up to 20 for the
better but only 5 for the worse, the results announce it, and `/status` shows it. A new life starts
with no marks.

**Depression** builds or eases (see [Depression](#12-depression)), and the
**personality** grows a little (see [Personality](#10-personality)).

### Pib, the demon who hates a rut 😈

If life goes **25 days without a big change**, Pib, a minor demon of
mild inconvenience, moves in. A big change is any of: a new or lost job
or pay change, a new partner or a break-up, a new lover, a move, a baby,
a pet arriving or leaving, a new form, going somewhere, a mutation, a
meltdown, going mad or getting depressed.

While Pib lives with you:

- **A prank every night**, listed with the everyday costs: your keys in
  the freezer (+3 stress), a bill paid in Monopoly money (−4 money),
  every alarm set to 4:13am... Now and then he does something nice.
- **"😈 Let Pib handle it"** joins about 2 in 5 polls. It's a hard
  option with big rewards (happiness, money, less stress, and a
  jackpot on a natural 20) and a big mess if it fails.
- **Money gambles**: whatever money the day's event wins is doubled, and
  whatever it loses goes up by a quarter. He loves a gamble.
- His own events turn up much more often (a deal, a dare, a party),
  and some of them can get rid of him. Sign his deal without reading it
  and, six days later, he invokes the clause he told you to ignore.

He leaves on his own the moment life changes in a big way again: he
gets bored. Having him move in earns **A Demon Moved In**; getting rid
of him with one of his own events earns **Exorcist**.

---

## 8. Money, work, home and debt

### Work

Jobs come from events and from the "Look for a job" activity. A job pays
a daily wage, and events can bring raises, promotions or the sack.

**Work trouble.** Once a life, rumours of a **restructure** start, and two
days later you have to apply for your own job: promotion, a pay cut,
redundancy money or the sack. There are also new managers (one is a
swan), pay freezes, a strike vote with a picket line, and an office that
moves into a lift.

- **Intelligence**: from 15 points away from 50, wages go up (or down)
  by 1% per point. Intelligence 80 earns 30% more; 20 earns 30% less.
- **Academics** (qualifications): the same, at 0.5% per point. Academics
  80 earns 15% more. It also makes **new jobs pay better**: whenever an
  event gives the character a new wage, it's 0.8% higher per academics
  point above 50 (80 gets offers 24% better), or lower if grades were
  poor. Job hunts and interviews also check it.
- **Job performance**: the same, at 0.8% per point (80 earns 24% more).
  It also helps with promotions. Good work events raise it.
- **Personality**: driven people earn up to 20% more, laid-back people
  up to 20% less.
- Every job adds +1 stress a day.

### Home

| Living | Rent and bills a day |
|---|---|
| With parents | 0 |
| Shared flat | 5 |
| Own place (rented) | 9 |
| Own house (bought) | 4 (the mortgage) |

Events move the character out (and sometimes back in), and any player
can start a house hunting vote with `/home`:

| `/home` choice | Costs up front | Needs |
|---|---|---|
| Move into a shared flat | 25 | living with your parents |
| Rent a place of your own | 50 | a job |
| Buy a house | 235 | a job |
| Offer your parents board | 10, then 3 a day | living with your parents |
| Move back in with your parents | 5 | age 45 or under |

(From age 25 these costs are half as much again, like other prices,
except the house, which is always 235.) Homeowners can't be evicted.

#### Parents losing patience

From **19**, every day spent living at home uses up your parents'
patience (not at university, or away). With a job, or paying board, it
goes half as fast.

| After about | What happens |
|---|---|
| 20 days | Flat listings start turning up on your pillow |
| 45 days | They charge board: 2 a day (not if you already pay, or have no money) |
| 75 days | House rules: −1 happiness and +1 stress every day |
| 92 days | They change the locks, and you move into a shared flat |

Moving out resets their patience.

#### When things go wrong

Owning a **car** or a **house** brings trouble of its own. Cars have odd
noises, MOTs, flat batteries and dents; owners of a house get damp,
leaking roofs, a lean and wasps who charge rent. Anyone who has moved
out can be burgled. The noise, a failed MOT, the damp and the roof can
turn into trouble that [gets worse every night](#spreading-disasters-).

### Savings

Money over 100 slowly goes on treats: 2% of the amount over 100 each
day. Big spenders spend more and enjoy it (+happiness); thrifty
characters spend less.

### Investing 📈

`/activity` "Money Matters" puts money into a pot, or takes it out again.
Each costs **40 money** to put in, and you can hold one of each at a time.

| Pot | Every night |
|---|---|
| 🏦 Savings account | Grows by 0.5%. Never falls |
| 🥖 Shares in the bakery | Anything from −5% to +7%, with a 1% chance of losing half |
| 🐹 The hamster fund | Anything from −16% to +21%, with a 3.5% chance of losing half |

You only get the money back when you vote to take it out, and you get
whatever the pot is worth then. `/status` shows the value. No pot grows
past **200** (five times what you put in). Investments are lost when the
character dies. Shareholders and fund backers get the odd event of their
own.

### Debt

Money can go below zero. Debt hurts every day:

| Debt | Every day |
|---|---|
| A little (up to 20) | +1 stress, −1 happiness |
| More than 20 | +3 stress, −2 happiness |

Debt alone never pushes stress past 75: at that point it only costs
happiness. It won't kill on its own, but it leaves no room for
anything else to go wrong.

**Ways out of debt:**

- **Parents help out**: a character living with their parents and with
  no job gets up to 3 a day towards the debt.
- **Housing benefit**: a character in debt with no job who has moved
  out gets their rent covered (up to 5 a day in a shared flat, 9 in a
  place of their own), so rent alone never sinks them deeper.
- **Items stop costing**: with money below 0, shop items, memberships
  and parental board stop charging (and their daily joys stop too) until
  the debt is paid off.
- **Debt advice**: when money is −60 or lower, a debt advice event can
  turn up. A debt relief order only works once a life.
- **The car boot sale**: when money is −25 or lower, a car boot sale can
  turn up. Sell the car, the hot tub or the gaming PC, or cancel the gym
  and the season ticket, to stop their daily costs (if someone buys).
- **Moving home**: an eviction can send them back to their parents.
- And of course: a job.

**Ignoring it makes it worse.** Hiding the debt letters in the drawer
(at the clinic) or ignoring an eviction notice, and getting it wrong,
makes the **bailiffs** come after you (see [Wanted](#wanted-)).
Selling your belongings to stop an eviction takes the hot tub and the
gaming PC with them, and cancelling the gym costs you standing with the
Gym Chads. Asking your family for help in an eviction works, but a week
later your mum sends a ledger of who owes what.

Being in debt is also −3 on any roll that checks money.

---

## 9. Growing up and growing old

Each poll is one day. How many days make a year depends on the stage
of life:

| Stage | Ages | Days per year | Money amounts |
|---|---|---|---|
| Teen | 16–17 | 14 | ×1 |
| Young adult | 18–24 | 10 | ×1 |
| Adult | 25–64 | 7 | ×1.5 |
| Senior | 65+ | 5 | ×1.5 |

A whole life is roughly 430 days: about seven months at two polls a
day. Each stage has its own events (school for teens, college for young
adults, and so on).

**University.** The poll after the 18th birthday is **The University
Decision**, job or no job (a meltdown or an ambush can push it back a few
days). With a job, you choose between quitting to study and sticking with
it. It can also turn up again by chance up to age 24.
College cards only turn up if they get in, and they
come up often while studying. **Every student graduates**: graduation
comes 30 days after getting in (later if they're away or not themselves),
ends student life and gives them a degree.

**Cards fit the character.** Cards and choices that talk about a car,
children, a pet, a partner or living with parents only turn up when that's
true, or are worded so it doesn't matter.

**Getting older**

- From 50, the most health the character can have drops by 1.5 a year
  (never below 30). At 70 the top is 70. Each
  [injury](#injuries) takes 5 more off.
- From 68 the character can have a **health scare** overnight: a fall
  on the stairs, a bad chest, a dizzy spell, the heart skipping a beat.
  Each costs 5 to 12 health (some add a little stress or sadness). The
  chance is 3% a night at 68, 1% more for every year after, up to 15%.
  A fit character (fitness 70+) has them half as often.
- From 75 there's a chance each year of dying peacefully of old age:
  9% at 75, 18% at 76, 27% at 77... up to 95%. It's spread over the
  year's days. A **frail** character (health 25 or less) is twice as
  likely to go; a **hale** one (fitness 70+ and health 50+) half as
  likely. Keeping fit in old age really does buy time.

**The last act**

Seniors get their own events: the bucket list, writing a memoir, a
letter from the ex, one last contest with the rival, a fall in the
hallway, writing the will and one last adventure. Some options are
risky, and a few are ☠️ deadly. Doing a big thing on the list (a
skydive, a road trip, a first tattoo, a memoir, making peace with the
ex, beating the rival, a voyage, a summit) ticks off a **bucket-list
dream**. Tick off three for the Bucket List achievement.

---

### The four doors 🚪

At 22 the channel is shown four doors, and picks **one, or none**. There's
no second chance.

| Door | What you get | What it shuts, besides the other doors |
|---|---|---|
| Committee | +1 on intelligence rolls | The heist |
| Van (a life of petty crime) | +2 money a day | The council election |
| Llama cult | +1 social a day | The song contest |
| Stage | +1 on social rolls | |

Each path is a three-part story over the following weeks, and reaching the
end of it earns an achievement. Any part lets you walk away, but the other
doors stay shut.

## 10. Personality

Every new life rolls a random personality on seven scales. Each scale
goes from −2 to +2: 0 is balanced (not shown), ±1 is mild, ±2 is strong
("Very daring"). Most characters are balanced on most scales.

| Scale | Low side | High side | What it does |
|---|---|---|---|
| 🗣️ | Shy | Outgoing | ±1 per point on social rolls; social settles higher or lower; outgoing people get lonely sooner. More friend, dating, celebrity and internet events |
| 😄 | Grumpy | Cheerful | ±1 on happiness rolls; happiness settles higher, stress lower. More family chaos, fewer neighbour rows |
| 🔍 | Easily bored | Curious | ±1 on intelligence rolls; intelligence settles higher. More school, college, invention, time travel and alien events |
| 🏃 | Couch potato | Sporty | ±1 on health rolls; a little more stress. More sport and travel, less home life |
| 💼 | Laid-back | Driven | ±10% wages per point; more stress. More work, weird jobs and money events |
| 🎢 | Cautious | Daring | ±1 per point on **hard** options, ∓1 on **easy** ones. More supernatural and spider events. Pulling off a daredevil stunt makes you more daring; some failures scare you off |
| 💸 | Thrifty | Big spender | Worse at money rolls; spends more on treats and enjoys them. More money and food events |

"More events" means those kinds of event are drawn more often (or less
often, on the low side).

### Personality grows

The personality isn't fixed. Every day it leans a little:

- **Your choices.** Picking the hard option leans daring, the easy one
  cautious. Spending money leans big spender, earning it thrifty.
  Taking a job or a raise leans driven, quitting laid-back. Options
  that check social, intelligence, health or happiness lean outgoing,
  curious, sporty or cheerful. A choice is compared with the other
  options on offer, so it only counts when you chose something
  different from the average. Fate's picks and no-vote nights don't
  count.
- **How they live.** Days spent very social, very happy, very clever,
  very fit or very stressed (or the opposite) lean the matching scale
  a tiny bit.

Once a scale has leaned far enough one way, it moves one step. The
results post tells you when it happens. A few events can also change
the personality directly (each card only once per life).

### What they're known for 👀

Some choices say what kind of person the character is: owning up or
blaming the vending machine, sharing the chips or selling the tickets.
These count **whatever the dice say**. The results tell you when one has.

Pick four more of one kind than of its opposite, and word gets round:

| Known to be | What it does |
|---|---|
| **Honest** | +1 on social rolls |
| **Shifty** | +1 on intelligence rolls |
| **Kind** | +1 social a day |
| **Selfish** | +1 money a day |

- Doing what they're known for gets **+1** on the roll. Doing the opposite
  gets **−1**: nobody expects it of them.
- Each one brings events of its own, from people who've heard.
- Anyone can change. Enough of the opposite and people stop saying it.
- Fate's picks and no-vote nights don't count.

---

**It opens choices.** Once a name has stuck, some events offer an extra
choice only that sort of person could make, such as leaving a cake under a
rude note, or giving a goose your word.

## 11. Love, family and pets

### Partners

The character is single, dating or married. Events start, deepen and
end relationships. Dating costs 1 money a day and gives +1 happiness;
married life gives +1 happiness.

When a partner leaves, they become the character's **ex**, a member of
the [recurring cast](#16-the-recurring-cast) who starts out "not a
fan" and may turn up again.

### Compatibility

A new partner rolls a personality too. For each scale where you both
have a leaning, the same side adds 1 and opposite sides take 1 away
(two daring people get on; daring and cautious clash).

| Compatibility | Every day | Relationship and family rolls |
|---|---|---|
| Made for each other (+3) | +2 happiness | +1 |
| Great match (+2) | +1 happiness | +1 |
| Good match (+1), Getting along (0), Some friction (−1) | nothing | 0 |
| Bickering (−2) | +1 stress | −1 |
| Chalk and cheese (−3) | +1 stress, −1 happiness | −1 |

`/status` shows the partner's personality and how you get on.

### More than one partner

The character can have lovers alongside (or instead of) a main partner.

- Each lover: +1 happiness and −1 money a day.
- With a dating or married partner who doesn't know, it's an **affair**:
  +1 stress a day per lover (at most +3).
- If the partner has agreed to an **open relationship**, there's no
  affair stress. The arrangement ends when that partner leaves.
- A partner will forgive an affair once: after "Confess and beg" works,
  that option is gone if you're caught again. A new partner starts with
  a clean slate, so forgiveness doesn't carry over to them.
- **Juggling**: every partner beyond the first is **−3** on romance
  rolls (relationship, dating and affair events) and on any option that
  would add another partner. This ignores the ±5 cap, so a big harem
  really does need a natural 20.

### Love from further afield 👽🐸🦇

Some of the people met in other places, or visiting from them, can be
asked out, or (if the character already has a partner) seen on the
quiet. It takes a grown-up, and an event where they turn up.

| Who | Where you meet them |
|---|---|
| Vimsy, an alien | at home |
| Ribbeth, a frog | at home |
| Lucien Vale, a vampire | at home |
| Clover Stitch | in Thimbledown, while miniature |
| Tansy Moth | in Lintwold |
| Bogdan Spoonwright | in Flumpania |

As main partner, they may one day suggest a child: a half-alien,
half-frog and so on. That child is yours for life, gives a small bonus
of its own and has its own events.

### Children

Each child costs 1 money a day and adds stress (at most +2 a day), but
gives +1 happiness. When the character turns 55 the kids have grown up
and just visit (+1 happiness a day).

### Pets

Each pet costs 1 money a day; having any pets is −1 stress a day.
A few events can bring one home: a chick from Bertha the hen, Daisy the
cow, Sir Waffles the famous dog, the bat from a goth phase, a cygnet from
the swan's nest, Gordon the snail, a goat (from the rumour, the surprise
party, a goat negotiation or a wedding), the Admiral the parrot (from
winning his friendship), Lady Whiskers the gerbil, a goat that guides you
round the world, Doughreen the sourdough, a wedding peacock, a pet
dinosaur and, on a perfect day, Kevin
the pie.

---

## 12. Depression

Bad days add up.

- A day ending with **happiness 30 or less** adds 1 **gloom**, or 2 if
  stress is also 60 or more.
- Any other day takes 1 gloom away.
- At **8 gloom** the character becomes **depressed**. `/status` warns
  you from 4 gloom ("feeling the gloom").

While depressed:

- **−2 on every roll**, except on depression events (getting help,
  reaching out), which are the way out.
- Happiness settles 15 lower than usual.
- −1 social every day: they withdraw from people.
- Depression events turn up much more often.

**Getting better**: a good day (happiness 45+ and stress under 60) takes
2 gloom away, and some events help more. The depression lifts at 0
gloom. Coming through it earns the **Through the Fog** achievement.

**The man in the bunny suit**: on a gloomy day (any gloom at all), the
character may meet a creepy man in a pink bunny suit. Is he real? Nobody
else ever quite seems to see him, and the game will never tell you.
Once met, he's part of the [recurring cast](#16-the-recurring-cast) for
the rest of the life, depressed or not. While he's around and the
character is depressed, he taunts them:

- good days take only **1 gloom** away instead of 2;
- **−1 on depression events** (the way out), as he sniggers in the corner.

Telling him to leave and never come back (a hard roll at one of his
visits) gets rid of him for good, and his taunts with him.

Debt is the usual cause, so depression never makes debt harder to pay
off: wages and parents' help aren't affected.

---

## 13. Stress meltdowns

Push stress too high and the character may snap. From **stress 80**,
the day's event can be replaced by a **meltdown**: a tantrum, a
breakdown, something thrown across the room. The poll and `/status`
show the meltdown risk.

| | Chance the day is a meltdown |
|---|---|
| Stress 80 | 8% |
| Each point of stress above 80 | +1% |
| Each meltdown in the last 7 days (the spiral) | +5% |
| Most it can be | 60% |

Meltdowns tend to make things worse (failing one adds more stress), so
one can lead to another. Three in a week earns **Tantrum Spiral**, ten
in a life **Pressure Cooker**. The way out is to bring stress down
below 80.

---

## 14. Moods

Moods are short-lived feelings that events give the character. They
work like traits while they last (bonuses or penalties to rolls, small
daily effects, some kinds of event likelier) and then wear off by
themselves. `/status` shows them with the days left. Getting the same
mood again starts its days afresh. Some moods only come from a perfect
roll or a disaster (a natural 20 or a natural 1): going viral after a
brilliant speech, say, or turning soggy after falling in the pond.

| Mood | Lasts | What it does |
|---|---|---|
| Humiliated | 3 days | −1 social rolls; +1 stress a day |
| Smells of fish | 2 days | −2 social rolls |
| Soggy | 2 days | −1 happiness rolls |
| Electrified | 2 days | +1 intelligence rolls, −1 health rolls |
| Hungover | 1 day | −2 intelligence rolls, −1 health rolls |
| Smug | 3 days | +1 happiness rolls, −1 social rolls |
| Inspired | 3 days | +2 intelligence rolls |
| Heartbroken | 4 days | −1 social rolls; −2 happiness a day |
| In love | 3 days | +1 social rolls; +1 happiness and −1 stress a day |
| Pumped | 2 days | +1 health rolls |
| Paranoid | 3 days | −1 stress rolls; +1 stress a day |
| Going viral | 3 days | +2 social rolls |
| Golden | 3 days | +1 happiness and social rolls |
| Wired | 2 days | +1 intelligence rolls, −1 health rolls; +2 stress a day |

### Moods that fuse

Two moods at once can fuse into a third:

| Moods | Become |
|---|---|
| Soggy + Electrified | **Short-circuited** (3 days): −2 intelligence rolls, −2 health a day |
| Humiliated + Going viral | **Living meme** (4 days): +1 social rolls, +1 stress a day, more internet fame events |
| Hungover + Inspired | **Mad genius** (2 days): +3 intelligence rolls, −1 health rolls, more invention and time travel events |
| Pumped + Smug | **Insufferable** (3 days): +2 health rolls, −2 social rolls |
| Heartbroken + Hungover | **Sad karaoke** (2 days): −1 social rolls; −2 stress and −1 happiness a day |
| Smells of fish + In love | **Heartbroken**: love does not conquer the smell of fish |

Some events only happen while the character is in a certain mood.

### Strange moods

Once in a life (in about one life in five), the character may be taken by a **strange mood**: an
urge to make something, over two or three polls in a row. While it lasts
they're *in a strange mood*: −1 on social rolls and +1 stress a day.

**A fey mood** (happiness 30 or more, and not depressed) wants things
that shine. The channel picks one:

| Material | Becomes |
|---|---|
| Brass doorknobs | The Orrery of Small Tuesdays: +3 intelligence rolls |
| The good cutlery | The Silver Lute of Polite Applause: +3 social rolls |
| A stained-glass window | The Stained-Glass Crown: +3 happiness rolls |
| Bottle tops | Bottle-Top Armour: +2 health and +1 fitness rolls |

The next day it wants **something that grew**. A success gives *the
right materials* (+2 on intelligence, happiness, health and fitness
rolls); a failure, at either step, gives *the wrong materials* (−2 on
intelligence and happiness rolls). Then the creation poll: finish the
work in the material gathered, slide a sandwich under the door (a
Baffling Artefact: +1 intelligence and +1 happiness rolls), or break
the door down and end it with nothing.

**A fell mood** (happiness 35 or less; depression makes it likelier)
wants things nobody wants, and goes straight to the creation the next
day. Finishing the work is a ☠️ **deadly** option (a natural 1 kills):

| Material | Becomes |
|---|---|
| Bones from the Sunday roast | The Sunday Roast Bone Flute: +3 social rolls, +1 stress a day |
| Hair from the shower drain | The Drain Hair Tapestry: +3 intelligence, −1 social rolls |
| Teeth from the dentist's bin | The Throne of Lost Teeth: +3 health rolls, −1 happiness a day |

Or the channel can stop it, at either step, and talk them round or get
them out for a walk: this also eases depression. Calling their mum on
the first day, if it works, ends the mood there and then.

**If the work fails**, the character has **gone mad**: −2 on
intelligence and social rolls, +2 stress a day, and more strange mood
events, including the way back (proper help, rest, or embracing it).
An artefact earns **Legendary Artisan**; going mad earns **The Mood
Took Them**.

---

### Something on their mind 🤔

After a big day (a natural 1 or 20, a meltdown, losing a job, a new
mutation, a change of form or coming home from away) a card may turn up
the next day asking whether to **dwell on it**.

Dwelling costs a little on some rolls for 4 days, then leaves a
**quirk** that helps for the rest of the life. Shaking it off costs
nothing and leaves nothing. A character has at most 3 quirks.

| After | The quirk |
|---|---|
| A natural 1 | Checks everything twice (+2 health rolls) |
| A natural 20 | Believes in themselves (+1 happiness and social) |
| Losing a job | Knows their own worth (+2 job performance) |
| A meltdown | Breathes before answering (+1 stress and social) |
| A new mutation | At home in their own skin (+2 happiness) |
| A new form | Takes anything in their stride (+1 health and happiness) |
| Coming home | Has seen a bit of the world (+1 intelligence and social) |

---

## 15. Wants and fears

The character always has **one thing they want** and **one thing they
fear**, shown on every poll, so the community has something to aim for
and something to dodge. Events that could make either happen turn up
three times as often.

| | What happens |
|---|---|
| **Want granted**: it happens (a pet arrives, a wedding, a success in a fitting event...) | +10 happiness, −5 stress |
| **Want let go**: not granted within 10 days | −3 happiness |
| **Fear came true**: a high or extreme failure in an event that fits it | +10 stress, −5 happiness |
| **Fear conquered**: a high success (or better) in an event that fits it | +7 happiness, −7 stress |
| **Fear faded**: it never came up in 10 days | nothing |

Once a want or fear is over, a new one comes along the next day.

Wants include a pet, falling in love, getting married, a baby, internet
fame, winning something, striking it rich, an adventure abroad, a
better job, a place of their own, a brilliant invention, meeting a
celebrity, a brilliant night with friends, or something truly strange.
Fears include animals (especially geese), ghosts, embarrassment online,
flying, aliens, the boss, the neighbours, new food, going broke, being
dumped, hospitals (conquer it by getting through Knocking on Death's Door too) and family gatherings. Some only make sense in some
situations (a single character won't fear being dumped).

Achievements: **Dreams Come True** (30 wants granted in one life),
**Fearless** (30 fears conquered) and **Living Nightmare** (5 fears
come true).

---

### Life ambitions 🌠

A want lasts a few days. An **ambition** is for the whole life. The day
after the 18th birthday's big decision, the channel votes on what the
life is for:

| Ambition | Its four steps, in any order |
|---|---|
| 💎 Make a fortune | Earn a wage • save 200 money • save 500 • save 1,000 |
| 🏡 Raise a family | Find someone • leave the parents' house • get married • have a child |
| 🎗️ Be the pride of the town | Standing 5+ with the neighbours • standing 5+ with the council • social 70+ • standing 8+ with either, or win the election |
| 🗝️ Get to the bottom of this town | Meet somebody who can't be explained • standing 4+ with the frogs, the appliances, the cult or Grizelda • bring something odd home • be changed by it |
| 🧭 Have a great adventure | Learn to drive • fitness 65+ • live somewhere of your own choosing • see somewhere else |

- Whatever the dice say, the ambition you vote for is the one you get.
  Events that fit it turn up more often from then on.
- Every poll shows the steps, done and left. One step is ticked off a
  night, for **+5 happiness**.
- After the **second step** comes a crossroads: a choice about what the
  ambition is worth. What you pick there sticks, however the dice fall.
- All four steps fulfil it: **+15 happiness**, **−10 stress**, the
  achievement **A Life's Work** and its own epitaphs.
- At **40** and **65** the channel is asked again. Pick the same one to
  carry on from where you'd got to, or change direction.

The death notice says how far they got.

**Fulfilling it opens more.** Each fulfilled ambition brings an event of
its own, once a life, and some ordinary events gain a choice: an accountant
for the rich, a whole street on your side for the pride of the town, stories
to tell for the adventurer.

### The town mystery 🔍

Once in every life, somewhere between day 20 and day 60, something
happens in town that has **the police puzzled**. It might be a murdered
marrow, a stolen minute, a missing statue, a bell that moos or every left shoe
on the street. Inspector Dimmock has no
idea who did it, so it's up to the channel.

There are six suspects, and **one of them did it**. Who it was is
different in every life.

| Suspect | Shoes | Hand | Hours |
|---|---|---|---|
| 🔭 Mr Pemberton | small | right | night owl |
| 🧁 Doreen | small | left | early bird |
| 🍦 Mr Frost | big | left | night owl |
| 🎩 Maurice | small | left | night owl |
| 🔧 Big Sue | big | right | early bird |
| 📚 Mrs Quill | small | right | early bird |

- The case takes five or six polls, a few days apart, with ordinary
  events in between. It waits while the character is away from home, or
  is something that can't help, like a frog or a garden gnome.
- Investigating can turn up **three clues**: the size of the shoes, the
  hand that wrote the note, and the time it was done. A success finds the
  clue that option is after. **Clues are always true**, and all three
  leave exactly one suspect.
- `/casefile` shows the clues so far, the suspects and anyone already
  cleared. It's on every poll about the case too.
- Then the channel **names somebody**. Here **the truth decides, not the
  dice**: name the culprit and it always works, name anybody else and it
  never does. The roll only decides how gracefully.
- Asking for more time may find a missing clue. After that, or after a
  wrong name, there's **one last go**.
- Somebody wrongly accused thinks less of the character (−2 opinion), if
  they've met, and accusing badly can cost standing with the neighbours.

Solving it brings happiness, money, **+2 standing** with the neighbours,
**+1** with the council, the trait **Cracked the case** (+1 on rolls that
check intelligence) and the achievement **Case Closed**. Solved or not,
the truth comes out when the case is over.

### The impostor 👁️

One day there's a clipboard on a bench: somebody in town has been
**swapped for an alien**, who is doing their best.

- It's one of six people: Mr Pemberton, Doreen, Mrs Dallow, Mrs Crumb,
  Big Sue or Maurice.
- For the next couple of weeks the **daily results** sometimes mention
  somebody's odd moment (marked 👁️). Everybody has **one**. Whoever was
  swapped has **two**. Nobody writes them down for you.
- After the last one, everybody is in one room and the channel says who
  it is. The truth decides, not the dice, and there's only one go. You
  can also let the visitor stay.

### The treasure map 🗺️

Four quarters of an old map turn up in four different events. Get one,
and the others turn up much more often.

- Each quarter says one true thing about the place. **Any three are
  enough** to leave only one of six places. `/casefile` lists what's true
  of each.
- The channel gets **one dig**, and the truth decides. The right place is
  worth a lot of money. You can also frame the map and never know.

### The Order of the Left Spoon 🥄

An invitation comes from a secret society with very particular manners,
which nobody is allowed to explain.

- There are three things to get right: **hat** on or off, **one knock or
  two**, and which **hand** holds the spoon. Six ways of doing it are on
  offer, and one is right.
- The Order **tuts once for each thing you got wrong**, without saying
  which. `/casefile` keeps count.
- You have **three meetings**, three days apart. Get in, and the
  character has a **+1 on social rolls** for life.

### The charming stranger

Mr Sterling has a very good hat and a business in warm chairs. In some
lives he's honest. In others he isn't. Every time he turns up, the poll
describes **something he does, and it's always a true sign**. The last
time, the channel can trust him with real money, send for the inspector
or walk away. If you're right about him, it pays. If you're wrong, it
costs.

### The wager over the hedge 🤞

If the character knows Mr Pemberton, he may bet that they can't keep a
promise for **10 days**: no spending, nothing hard or nothing easy.

- Every poll marks the options that would **lose the wager**. Only what
  the channel picks counts, not fate.
- The stake grows by **10 money a day**. Break the promise and it costs
  up to **30**, but never puts the character in debt.
- Half-way through he offers **half the stake** to stop, or to **double**
  both the stake and the loss.

### The town goes quiet

One morning, everybody has gone. That's all we know.

## 16. The recurring cast

Some people keep coming back. It's the same world every time, so most of
them are the same person with the same name in every life. Only the rival,
the boss and the ex change:

| | Who |
|---|---|
| 😈 Rival | Someone who keeps turning up to compete with them. A new one each life |
| 🔭 Nosy neighbour | Mr Pemberton |
| 🧙 Mysterious mentor | Sensei Kevin |
| 💔 Ex | Whoever the character's last partner was |
| 🐰 Creepy man in the bunny suit | Sir Hopsalot. Only met on a gloomy day (see [Depression](#12-depression)) |
| 🤡 Cursed porcelain clown | Bobo the Unforgiving. Only met at the cursed car boot sale (see below) |
| 🐹 Gerald the hamster | Gerald. Only met by helping him escape his cage (see below) |
| 🌳 Talking tree | Madam Elvira. Only met when burying the gossiping diary goes terribly wrong (see below) |
| 📰 Gary the reporter | Gary. Only met when he won't leave your lawn (see below) |
| 🧪 Crazy scientist | Doctor Sprocket. Lives down the road (see below) |
| 🧹 Witch | Old Agnes Nettle. Met in her parking space or on the allotment (see below) |
| 🐉 Tax inspector dragon | Mr Smouldersby |
| 👽 Alien with a clipboard | Znarf |
| 💪 Strongest gran in the gym | Bernadette. Only gym members meet her |
| 📮 Postie | Mrs Dallow, whose letters are not always written yet |
| 🍲 Dinner lady | Mrs Crumb, who remembers your order |
| 👔 Boss | Somebody new with each job. Lose the job and they're forgotten |
| 🐶 Dog lawyer | Biscuit, in a tie |
| 📚 Head librarian | Mrs Quill |
| 🧁 Neighbour at number 14 | Doreen |
| 🧛 Lonely vampire | Mr Ashgrove |
| 🍦 Ice cream man | Mr Frost, who keeps odd hours |
| 🧸 Imaginary friend | Captain Wobbles, whom nobody else can see |
| 🔧 Handywoman | Big Sue |
| 🎩 Amateur magician | Maurice |

The character only knows them once an event has introduced them, and what
they think of the character starts fresh each life. After that they turn up
in their own events, and each remembers how they've been treated:

| Opinion | Called | On their events |
|---|---|---|
| −5 | Sworn enemy | −2 |
| −4 to −3 | Holds a grudge | −2 or −1 |
| −2 to −1 | Not a fan | −1 or 0 |
| 0 | Neutral | 0 |
| 1 to 2 | Warming up | 0 or +1 |
| 3 to 4 | A big fan | +1 or +2 |
| 5 | Would die for you | +2 |

The roll bonus is half their opinion, rounded towards zero. Events can
also send someone away for good, or turn them into the character's
best friend. A partner who leaves becomes the ex, starting as "not a
fan".

**Moving away from your rival**: once a rival is your arch-nemesis,
moving house can go wrong. On a plain failure they move in next door,
and on a natural 1 they turn out to be your new **landlord**. Either way
a first spot of trouble arrives within three days (a hedge war, or a
letter full of new charges), and more can follow until the channel
settles it: by making peace, getting away or a perfect result. Moving
home, even back in with the parents, also leaves them behind.

Putting up a bigger billboard instead has its own risk: a plain failure
gets you fined, and costs you 2 standing with the Council.

**The ex next door**: saying goodbye to the ex for good can go badly
wrong. On a natural 1 they have just moved in next door. A first spot of
trouble (their washing line) arrives within three days, and more can
follow until the channel settles it. If somebody new becomes the ex, or
the character moves home, the trouble ends.

**The porcelain clown**: once a life, the character may buy a cursed
clown at a car boot sale, and the channel's choice decides what it
becomes. Befriending it (or reading the small print politely) makes it
a friend; selling it on, or getting any of those wrong, makes it hold a
grudge; a successful exorcism gets rid of it for good. A friendly
clown offers to help out and, once it's "a big fan" (4 or more), may
ask to be the character's best friend. A clown with a grudge comes
back for revenge, and at −4 or worse it takes over the house, which is
the channel's chance to smash it, sign a peace treaty or hand it back
to the old woman who sold it. Its birthday can turn it either way.

**Gerald the hamster**: when a teenager helps Gerald escape (a
success or better), he remembers it. Once he's "warming up" (1 or
more) he turns up to repay the favour: scouting for loose change,
guarding your back, or quizzing you before a test (which can raise
academics). Treat him badly and he sulks. Handing his blueprints in as
a science project is a gamble too: it can raise your academics, or lower
them if it goes wrong.

**The talking tree**: a teenager who buries the gossiping diary in the
garden and rolls a natural 1 wakes up to a small tree reciting their
Year 9 poetry. It joins the cast. Once it likes you (1 or more) it turns up
to hold poetry nights in the garden or to run for mayor, and it takes it
personally if you're unkind. Separately, a natural 1 on writing fake secrets
in the diary brings reporters to the lawn the next day.

**Gary the reporter**: if the character admits the lie to the reporters
and only just succeeds, one of them stays. Gary joins the cast, is sure
there's an enormous cover-up and keeps trying to trick you into admitting
"the truth": as a window cleaner, with a suspicious award, or with a shed
full of red string. Once he's "not a fan" or worse, he may offer one last
chance to be rid of him.

**What the neighbours make of the reporters**: admitting the lie on a
natural 1 costs 2 standing with the Neighbours. Playing the part gains 2
on a natural 20 and loses 2 on a natural 1.

**The witch**: the character meets her by parking in her space or by
being challenged on the allotment. Upset her there and she may turn them
into a frog. Afterwards she pops round to borrow newts, offers broom
rides if she likes you (2 or more) and arrives with a list if she doesn't
(−2 or worse).

**Stealing her powers** 🐸: very rarely, you find the witch asleep. Read
her spell book, borrow her wand or try on her hat, and a **natural 20**
takes her powers for the rest of the life. From then on polls have an
extra option: **turn someone into a frog**. It picks someone from the
cast (whoever the event is about, if it's about one of them), or a
passing stranger.

| Result | What happens |
|---|---|
| Success | They're a frog. A cast member is gone for good |
| Mild failure | The spell fizzles |
| Plain failure | It bounces back: **you** are the frog |
| Natural 1 | You're a frog **and** the witch gets her powers back |

Using it costs a little social, win or lose. There's no frog option on
no-vote nights, in `/shop` and `/activity`, while you're a frog or while
you're away from home. Sooner or later the witch comes to ask for her
magic back, and you can hand it over or try to keep it.

**Best friends**: the character can have only one best friend at a time.
Some events give one however well they go, and many others give one on a
natural 20, often the very person or creature you were dealing with
(Glorp, Brainbox, Derek and so on). The first best friend keeps the spot:
later chances still go well, but change nothing about who it is. Lose your
best friend and the place is free again.

**The crazy scientist**: a bang and a flying shed roof introduce them,
at any age. After that they turn up through the whole life: helping with
a school science fair, asking you to drink a tonic (which can give you a
mutation), accidentally making a second you, and offering old folk a
youth machine. Once a life they may also turn on their **shrink ray**.
Volunteer and you're shrunk for certain; pull the plug or run for it and
a failed roll shrinks you anyway (see
[Forms](#21-forms-werewolves-vampires-ghosts-gnomes-and-more)).

### The town gets on without you 🏘️

The recurring townsfolk have lives of their own. Overnight, two of them
may become pals, fall out, start courting, make it up or split up, and
the day's results tell you. While something is going on, cards about it
can turn up: you might be asked to make peace, plan a romantic evening
or sit between a couple at the pictures.

### Pictures and the gallery 🖼️

Your server's admins can give the game's characters a picture: Pib,
Grizelda, Crumbles the toaster, the rival, neighbour, mentor, ex, clown and scientist,
the partner, a lover, the children, the pets, the best friend, the
henchperson and the hunters who come after a wanted character. When a
poll's event features one of them, their picture shows on the poll.
Pictures stay from one life to the next: the rival's picture is
whoever the rival is this time.

`/gallery` lists everyone who has appeared in the current life, when
they first turned up and how often, with the pictures of those who
have one. It starts empty with each new life. Shop and activity votes
don't count, only the day's polls.

---

### Townsfolk and town jobs 🏘️

Some people around town have a name and a way about them, but no opinion
of you to track: **Inspector Dimmock**, **Mrs Bellweather** and her machine,
**Auntie Dot** (not your aunt) and **Cousin Wilf** (not your cousin).

Three jobs can **change hands**, and what you pick at the poll can do it:

| Job | Who has it | Who takes over |
|---|---|---|
| Mayor | Odell | Plumtree |
| Vicar | Reverend Tansley | Reverend Okafor |
| Landlord of the Dog and Duck | Pugh | Fernsby |

From then on, events use the new name, the old holder can turn up again,
and some events offer choices that depend on it. Each new life starts with
the first holders.

## 17. Factions

Groups in town remember how the character treated them. Standing with
each goes from −10 to 10 and starts at 0 every life.

| Faction | Moved by |
|---|---|
| 🧛 The Vampires | vampire events |
| 🐸 The Frogs | frog events |
| 📋 The Council | bureaucracy events and other run-ins with the council, and a few options such as fixing the village finances, paying a parking fine or resigning as accidental mayor |
| 🏡 The Neighbours | neighbour events, and how you treat your nosy neighbour |
| 🪿 The Geese | any event that is mainly about geese, and how you treat them |
| 💪 The Gym Chads | gym events (only once you have a gym membership), and training with your membership |
| 🍞 The Appliances | sentient toaster and invention events |
| 🦙 The Cult of the Lesser Llama | cult events |
| 🗿 Grizelda, Goddess of Small Grudges | offerings at her altar (see below) |

**The four core factions** are the Neighbours, the Council, the Geese and
the Cult of the Lesser Llama. Every life keeps running into the first
three: about one day in nine belongs to the neighbours, and one in eleven
each to the council and the geese. The cult is much rarer (about one day
in 65) unless you choose to take up with it, by going to its potluck or
joining its singing, or to cross it by borrowing its llama. Then it is
about one day in fourteen, until you leave or make your peace.

**How standing changes**: every event that belongs to a faction moves
it by the result: +1 on a success, +2 on a natural 20, −1 on a
failure, −2 on a natural 1. The four core factions come up so often that
only a high success or a high failure moves them: a mild result leaves
your standing alone. Some options also raise or lower a standing on
purpose.

**The neighbours notice everything.** On any event at all, a result that
says they were pleased or put out moves your standing with them, even a
mild one: usually 1 point, or 2 when the whole street is involved or
something of theirs gets wrecked. Fry everyone's phones and it costs you
2; clear the street of leaves and it earns you 2.

**So does the council.** The same goes for the council and the mayor on
any event: get fined, reported or shut down and you lose a point; win a
plaque, a badge or the mayor's thanks and you gain one. It's 2 for the big
moments: fill the town's potholes and it earns you 2; reorganise every bin
collection in town and it costs you 2. Being put on hold or sent another
form changes nothing: that's just the council.

**And the geese.** Any goose will do, since they all talk to each other.
Impress one, feed one properly or lose to one politely and you gain a
point; insult one, or win one in a tombola, and you lose a point. It's 2
for things that will be talked about at the pond, such as reversing into
several of them. A goose stealing your hat changes nothing: that's not
about you.

| Standing | Called |
|---|---|
| −10 to −7 | Sworn enemy |
| −6 to −4 | Hated |
| −3 to −1 | Disliked |
| 0 | Unknown |
| 1 to 3 | Liked |
| 4 to 9 | Trusted |
| 10 | Honoured |

**The Gym Chads** are the bodybuilders at your gym: huge, whacky and
kind to a fault. They only turn up once you have a gym membership, and
their events are about spotting, shakes, posing lessons, flex-offs and
gentle interventions about leg day. Training with your membership
earns you a point of standing on a success. Even at their most upset,
they're more sad than angry: expect tissues and flapjacks.

At **4 or more**, a faction pays friendly visits; at **−4 or less**, it
makes trouble. Being Honoured earns **Pillar of the Community**; being
hated by two factions at once earns **Public Enemy**.

### Joining a faction 🗝️

Once in a while, somebody you stand out with starts a long story with you,
one card every day or two. You get **at most one of these in a life**, and
most lives get none. At the end you might belong to them.

| Story | Starts when you're an adult and | If you win through |
|---|---|---|
| 📋 **The Mole**: go undercover at the council | the council likes you (+3 or more) | **On the Council staff**: +1 on intelligence rolls, +1 money and +1 stress a day |
| 🏡 **The War of the Wheelie Bins**: a long, epic war with the street | the neighbours hate you (−4 or worse) | **Chief of the Street**: +1 on social rolls, +1 social and +1 stress a day |
| 🧛 **By Invitation**: run a vampire household | you've done the vampires a good turn | **Of the Household**: −1 stress and −1 social a day |
| 🐸 **The Pond Party**: frog politics | you've done the frogs a good turn | **Ambassador to the Pond**: +1 happiness and −1 money a day |
| 🦙 **The Humble Ascent**: climb the ranks of the Lesser Llama | you're one of its followers and the cult likes you (+2 or more) | **Of the Flock**: −1 stress and −1 money a day |

- Early in each story you can walk away. Your choices along the way open
  or close choices later, and the ending can be lost.
- **In the war, every fight counts.** Winning a battle improves your odds of
  claiming the street at the end, and losing one hurts them. The last great
  battle counts twice, and it matters whether you came armed. It can add up to
  +3, or take away up to 3. A weapon also gives +1 in the battles it suits: the
  armour in a charge, say, or the hose from your window.
- Members get **extra choices** on some ordinary events.
- **The flock only takes followers.** Stop being one, during the story or
  after it, and the story or your membership ends.
- Members have duties too: a card that comes round now and then. You can
  hand your membership back there, and a natural 1 on some of its choices
  gets you thrown out.
- Membership ends with the life, like everything else.

### The altar of Grizelda 🗿

Deep in the woods is the altar of **Grizelda, Goddess of Small
Grudges**. Your standing with her is her **favour**. You find the altar
as an event, or go there on purpose with `/activity` ("A Walk in the
Woods": the altar comes up the next day; or just leave her flowers for
+1 favour).

**Offerings** raise her favour:

| Offering | Costs | Favour (success / failure) |
|---|---|---|
| Money | some money | +2 / +1 |
| A little blood | some health | +3 / +1 |
| Your pet | the pet, and a lot of happiness | +5 / +3 |

**Boons** spend it. At **5 favour or more**, Grizelda may visit and ask
what you want: riches (−4 favour), a random mutation (−5), a curse on
your rival (−3), or, at **8 or more**, to become **her favourite** (−8:
+1 on happiness, health, social and intelligence rolls for the rest of
the life). Asking for nothing pleases her (+1).

**Smashing the altar** gets you the gems in her eyes (good money), but
she remembers, and it gets worse every time:

1. **First smash**: −5 favour, and the next day six enormous spiders
   move in.
2. **Second smash**: −5 favour and a **ball and chain** (−2 on fitness
   rolls, −1 on health rolls, +1 stress a day) until you get it off: a
   blacksmith, a hairpin, or begging her forgiveness.
3. **Third smash** (hard, and a natural 1 can kill): her favour drops
   to −10, and **Grizelda's darkness** follows you for the rest of the
   life: −1 on almost every roll, +1 stress a day. There's no fourth.

At **−4 favour or less**, she plays petty tricks on you until you make
peace. Becoming her favourite earns **Teacher's Pet**, smashing the
altar three times **Thrice Smashed**, and offering a pet **Where Did the
Pet Go?**.
### Wanted 🚨

Some crimes don't stay quiet. Walk out with the shopping when the
self-checkout breaks, paint a rude mural of the mayor, ride off on the
cult's sacred llama, steal the geese's bread, tunnel out of prison or run from the librarians, and if you get away
with it, you get the loot **and** become **wanted**. The hunter
remembers for the rest of the life, unless an event calms them down: a peace loaf for the goose, or earning the lead goose's respect as a goose herder lifts the geese's grudge.

| Hunter | Wanted for | While you're wanted |
|---|---|---|
| 🛒 The Shopkeeper | The self-checkout trolley | +1 stress a day; **`/shop` is closed** |
| 📋 The Bailiffs | The rude mural, or ignored debt letters and eviction notices | −1 on social rolls, +1 stress a day |
| 📚 The Librarians | Running from a library fine of 1994 (and winning) | −1 on intelligence rolls, +1 stress a day |
| 🦙 The Llama Cultists | Borrowing the sacred llama | −1 on happiness rolls, +1 stress a day |
| 🪿 The Geese | The bread, a lost goose duel on a date, a natural 1 throwing bread at the stampede, or a terrible day with the goose referee or the goose intern | −1 on health rolls, +1 stress a day |
| 🧺 Governor Thrupp | Tunnelling out of Little Bracing Open Prison | −1 on happiness rolls, +1 stress a day |

**Ambushes**: every day you're wanted, each hunter has a **15%** chance
to catch up with you, and the day's event is their ambush instead. You
can't veto an ambush or use a lucky reroll. Every ambush you survive
makes the next one from that hunter **10% likelier** (up to 60%): they
bring friends. A signed rock star is easy to spot, so the Llama Cultists
are another 10% likelier to find one. While you're **going viral**, every
hunter is 15% likelier to (the 60% limit still applies).

Every ambush has a way out. Paying up always works (it costs money, and
can still go badly); talking, tricking or fighting your way out can
end it too, if it succeeds. Running away only buys time. Giving
yourself up to Governor Thrupp always ends the hunt, but a failure puts
you back inside. If you're
declared dead and choose to **Enjoy being dead** (Officially Deceased), any success
calls off **every** hunter at once. Win a fight
and you keep a trophy: **the shopkeeper's big stick** (+1 on social
and health rolls) or **the crown of the Goose King** (+1 on happiness
rolls, animal events likelier). Lose a fight on a natural 1 and you
may not get up.

The wanted line in `/status` shows who's after you and their chance of
an ambush. Being wanted by three hunters at once earns **Most Wanted**;
the trophies earn **Took the Stick** and **Goose King**.

---

## 18. Traits and items

Traits are lasting bonuses, shown in `/status`. (Moods, blessings,
curses and mutations work the same way; they have their own sections.) Most add to rolls that
check a stat; some cost money or bring joy every day; some make certain
kinds of event more likely.

| Trait | How you get it | What it does |
|---|---|---|
| Spider powers | A mutant spider bite | +2 on health rolls |
| A pocketful of buttons | Earning them in Thimbledown | Lets you buy the feast there |
| Hero of Thimbledown | Standing up to the wasps | +1 on health rolls |
| Alien implant | The aliens | +2 on intelligence rolls, until a doctor takes it out or you sell it |
| Online cult following | Internet fame | +1 on social rolls |
| Best friend | Friend events, or a natural 20 on many others | +1 on social and stress rolls |
| Crumbles the pet toaster | Adopting the sentient toaster | +1 on intelligence rolls; toaster events twice as likely |
| A goose lodger | Failing to have the census goose in for tea | −2 money every day; goose lodger events twice as likely, and some can get rid of it |
| Crumbles' grudge | Offending the sentient toaster | −1 on rolls that check stress; the toaster plots against you, its events twice as likely |
| Depression | See [Depression](#12-depression) | |
| Gym regular | Going to the gym | Fitness events much likelier, sport a bit likelier |
| Course certificate | Passing a course | +1 on intelligence rolls |
| Leaf blower jetpack | A natural 20 on "Full throttle" in The Leaf Blower Jetpack | +1 on fitness rolls; daredevil events a bit likelier |
| The pond's ring | Accepting the frogs' gift when they like you | +1 on social rolls |
| The fridge-lifter's belt | A natural 20 on the fridge lift in Strongest Person in Little Grumbling | +1 on fitness and health rolls |
| The golden turnip | A natural 20 on the Flumpanian turnip-carving contest | +1 on happiness rolls |
| Uncle Ron's caravan | A natural 20 on chasing the runaway caravan | −1 money and +1 happiness a day; travel mishaps a bit likelier |
| Abduction loyalty card | A good review of the abduction | +1 on social rolls; alien events a bit likelier |
| The Ever-Glowing Teapot | A natural 20 on making the alien a proper brew in The Tea Tasting | −1 stress every day; +1 on social rolls; alien events a bit likelier |
| The forever-warm pebble | A natural 20 on keeping out of the exchange student Glorp's way | +1 on health rolls; cold-weather events (the power cut, being snowed in, icy pavements, the New Year dip, the frozen pond) each get an extra option that uses it |
| Penelope's signed helmet | A natural 20 on helping the astronaut with her maths | +1 on intelligence rolls |
| Chef Florian's apron | A natural 20 on cooking something incredible for the chef | +1 on happiness rolls; food disasters a bit likelier |
| The golden idol | A natural 20 on talking to the boulder | +1 on happiness rolls; chase temptations a bit likelier |
| Nan's knitted costume | A natural 20 on letting Nan knit your spider costume | +1 on social rolls; spider events a bit likelier |
| Best in Show rosette | A natural 20 training for Best in Show, or a natural 20 on the agility course as a werewolf | +1 on happiness rolls; pet events a bit likelier |
| Turbo mobility scooter | A natural 20 winning the village fête race on it | +1 on fitness rolls; sports and travel events a bit likelier |
| Death's silver token | A natural 20 giving the Reaper directions | +1 on health rolls |
| County Napping Open trophy | A natural 20 on the deep sleep title | +1 on happiness rolls |
| Office ghost | A natural 20 haunting the clerk (Officially Deceased) | Pays 3 money a day |
| Haunted | A natural 1 haunting the clerk | −1 on happiness and intelligence rolls, +1 stress a day, supernatural events twice as likely. Lasts until an exorcism succeeds: while haunted, `/activity` offers four ways to shift the ghost (`/token exorcise` doesn't) |
| Crown of Uncle Desmond | Finishing Uncle Desmond's board game (a natural 20 on "Play to win") | +1 on intelligence and social rolls; family chaos events a bit likelier |

### Life experiences 📖

Some things, once they've happened, stay true for the rest of the
life. They're shown at the bottom of `/status`, and the results say when
one is gained. They **never** change the dice, the stats or which events
turn up: they only decide which options (and the odd event) you get.

| Experience | How you get it | What it opens up |
|---|---|---|
| 🏅 Has run a 10K | Finishing the charity fun run | Just a record |
| 🎓 Has a degree | Graduating (the graduation goose) | A graduate-scheme job offer turns up |
| 🧳 Has seen the world | A year of travelling, or turning down a graduate job to travel | Just a record |
| 🛸 Can fly a saucer | Passing the saucer test (the careful way or the loop-the-loop) | Ways to fly yourself home from Galactic Services |
| 🤹 Can juggle on a unicycle | A natural 20 on the mentor's unicycle lesson | A busking card of its own (The Empty Pitch), and a juggling option at a job interview, the bunting row, the clown's birthday and your election launch |
| 🪦 Was officially dead | The Department of Records declares you dead | Just a record |
| 🥖 Master baker | A natural 20 hiding in the bakery during The Parking Ticket Incident | Baking your way out of trouble: a new cake when the wedding cake runs away, kneading the talking sourdough starter into line, or a peace loaf when the geese come for you |
| 🚗 Can drive | Pass a driving lesson or test as a teen or young adult (Behind the Wheel, the hearse lesson, the badger examiner) | Options that need a driver: driving to a hotel in a gale, a senior road trip, driving the coach, buying a car, and more. The sat-nav that's fallen in love with you only turns up for drivers with a car |

Until the character can drive, those options simply aren't offered, and
the driving-lesson events turn up often and keep coming back for another go (while they're
still a teen or young adult). Once they can drive, the lessons stop.
Each new life starts without any.

**The Parking Ticket Incident** only happens to car owners. Declaring
your car independent is a gamble: **any** failed roll, even a mild one,
loses you the car. An extreme failure while hiding in the bakery leaves
the character **Humiliated**.

### Injuries

A bad failure that **hurts** (5 health or more) can leave a lasting
injury: a 60% chance on an extreme failure, 35% on a high failure and
10% on a mild one. Injuries stay until they're treated, and each one
takes **5 off the most health** the character can have (never below
20).

| Injury | Effect |
|---|---|
| Bad knee | −1 on fitness rolls |
| Bad back | −1 on fitness and health rolls |
| Dodgy shoulder | −1 on fitness rolls |
| Weak chest | −1 on health rolls |
| Wonky wrist | −1 on intelligence rolls |
| Impressive scar | −1 on health rolls, +1 on social rolls |

To heal one, use `/activity` while injured: book a physio (costs
money), go gentle swimming (free but hard) or try the miracle cream from
the market (cheap). Each heals one injury on a success, and so does
resting properly or seeing the physio when "Something Went Ping" turns up. Three injuries
at once earns Held Together with Tape.

### Heirlooms

When a life ends, the next character inherits an heirloom, picked by
what the last one was best at:

| Best stat | Heirloom | Bonus |
|---|---|---|
| Intelligence | Dusty encyclopaedia | +1 on intelligence rolls |
| Social | Grandparent's address book | +1 on social rolls |
| Health | Lucky running shoes | +1 on health rolls |
| Happiness | Family photo album | +1 on happiness rolls |

### Shop items

The shop lists **everything**. What you can afford can be bought; for
the rest there's a **"Save for"** choice, and anything that needs
something else first (a licence, a place of your own) is listed under
"Not yet" with the reason.

**Saving up.** If "Save for" wins the vote, that becomes the savings
goal. `/status`, the shop and `/home` show how close you are. Voting to
save for something else replaces it. Buying the thing you saved for
gives **+10 happiness**. A house can be saved for too.

Money figures below are for under 25s: like other prices, they are half
as much again from 25. The camper van always costs 150.

| Item | Needs | Bonus | Every day | More of these events |
|---|---|---|---|---|
| Bicycle | 15 money | +1 health rolls | +1 fitness | the park |
| Metal detector | 15 money | | | the park, money |
| Fish tank | 15 money | | −1 money, −1 stress | home life |
| Telescope | 25 money | +1 intelligence rolls | | aliens |
| Piano | 50 money | +1 social rolls | | neighbours |
| Greenhouse | 25 money, a place of your own | | +1 happiness | allotments |
| Camper van | 150 money, a driving licence | | −2 money, +1 happiness | travel, camping |
| Second-hand car | 50 money | +1 social rolls | −2 money | travel, dating |
| Garden hot tub | 50 money | | −1 money, −1 stress | neighbours |
| Gaming PC | 25 money | +1 intelligence rolls | −1 social | internet fame |
| Gym membership | 10 money | +1 health rolls | −1 money | sport, and the gym chads (see [Factions](#17-factions)) |
| Season ticket | 15 money | | −1 money, +1 happiness | sport |
| Fancy kitchen | 50 money | +1 happiness rolls | | food disasters, family chaos |
| The Phoenix Amulet | 300 money | Cheats death once (see below) | | |
| Second-hand saucer | see [Going back](#going-back-) | | −2 money | aliens |

**Memberships.** Each costs 10 to join, and works like an item. Once
you're a member, `/activity` "Your Clubs" lets you go along.

| Membership | Bonus | Every day | More of these events |
|---|---|---|---|
| Allotment plot | | −1 money | allotments |
| Swimming pass | +1 health rolls | −1 money | the baths |
| Drama society | +1 social rolls | −1 money | amateur dramatics |
| Dance class | | −1 money, +1 happiness | |
| Village choir | | −1 money, +1 social | |

Most of the new things have an event of their own that only their owner
can meet.

With money below 0, items and memberships stop their direct debits: no
running costs, but none of their daily joys either (the hot tub goes
cold, the season ticket lapses) until it's back to 0 or more. Their
roll bonuses stay.

**Losing items.** A few unlucky events (a natural 1 when you keep Daisy
the cow, or bribing the tax dragon badly, say) take something from you. When they do, it's always the
**least valuable item you own**: the cheap trophies and keepsakes go
first, and the car or the Phoenix Amulet last. If you own nothing, you
lose nothing.

### The Phoenix Amulet 🐦‍🔥

A gold bird wrapped in flames that **cheats death once**, the way the
phoenix of legend rises from its own ashes. Buy it in `/shop`
("Burning a Hole": only offered once you have 300 money, and it costs
150 of it), or get it from a
rare market stall that wasn't there yesterday (haggle, do the old woman
a favour, or try to steal it).

When a character who owns the amulet dies, from anything at all, it
bursts into flame and they rise from the ashes with **40 health**. But
nobody comes back quite the same. One of these happens at random (each
creature is a little rarer than the rest):

- a new **mutation**
- they come back as a **frog**
- they come back as a **zombie**
- they come back as a **ghost**
- a **faint glow**, like embers, for ever (+1 on intelligence rolls, −1 on social)
- **a voice from the other side** (+2 on intelligence rolls, −1 on
  happiness, +1 stress a day)

The amulet is used up, and they can buy another. Cheating death earns
**Not Today**.

### The Sad Moon's Second Thought 🌙

A shimmering gift from someone who came back for their glove. It is **never
sold in the shop**. The only way to get it is a natural 20 when you choose to
wait for the owner on the **One Glove** card.

While you own it, a **natural 1 is rolled again** and the better roll counts.
The new roll can be anything, including another 1, which then stands. It
works **three times**, then fades away. It is an item, so unlucky events that
take things from you can take it (the Phoenix Amulet goes after it).

### The Flask of Hindsight and the Never-Quite-Dark Star

Two more rare gifts that are **never sold in the shop**. Each needs a natural
20 on one particular choice, and both are items, so they can be taken from you.

- **The Flask of Hindsight**: send your visitor home on **An Even Older You Pops
  Round**. While you own it you **can't die in a freak mishap** and you
  **never pick up a new injury**. Old age and everything else can still get
  you.
- **The Never-Quite-Dark Star**: unmatch politely on **Not From Round Here**. While you
  own it your happiness **never ends a day below 20**, and gloom builds **half
  as fast**, so depression is much harder to get.

### Cupid's Charm 💘

A tiny, slightly chewed golden arrow that Cupid left behind. It is **never
sold in the shop**. The only way to get it is a rare card at the church fete
(buy lots of tombola tickets, charm the lady running it, or quietly pocket
the arrow).

While you own it, every love option you play (romance, dates, affairs and
dating disasters) **rolls a natural 20**: always an extreme success, whatever
the modifiers. It never runs out. It doesn't help with anything outside love,
and more than one partner still costs you in other ways (stress, affairs).

### Spreading disasters 🔥🌊🐌🗣️

Some events can go badly enough to start a **disaster** that grows every
night until you deal with it: a **fire**, a **flood**, a **snail
infestation** or a **rumour**. Each one spreads through five places (the
fire goes kitchen, living room, stairs, bedrooms, roof).

- **Every night** it costs you, and the cost grows with how far it has
  spread: the fire costs 2 stress and 2 money a night per place it has
  reached, so 10 of each once it's on the roof.
- **Every night** there's a **45%** chance it spreads one place further.
- While one is happening, events about it turn up **three times as
  often**. A success puts it out for good; a failure spreads it straight
  away. These events can't be vetoed or rerolled with tokens.
- If it spreads past its last place, the **finale** happens and it's
  over: the fire burns the house down (−40 money, and back to living
  with your parents), the flood swamps the street (−50 money, −10
  health), the snails take over (you're **Ruled by snails** for the rest
  of the life: −1 on social rolls, −1 happiness a day) and the rumour
  makes you **Infamous** (−1 on social rolls).
- **A fire and a flood at the same time put each other out.**
- Disasters are at home: while you're away they wait, and don't spread
  or cost anything.

**Car and house trouble** 🚗🍄🏚️ works the same way, but with four stages
and the same 45% chance a night of getting worse.

| Trouble | Every night, per stage | If it reaches the end |
|---|---|---|
| 🚗 The car | +1 stress | The car is gone for good (−20 money) |
| 🍄 The damp patch | −1 happiness | −40 money, −8 health |
| 🏚️ The roof | +1 stress | −60 money |

A mechanic or builder calls two days after it starts, and you can also
send for one yourself with `/activity`. Events about it are more likely
while it lasts. Sometimes a car **can't be fixed**: a natural 1 on a
repair can write it off, and you can always sell it for scrap. If you no
longer have the car or the house, the trouble ends.

### Everyday hardships

Ordinary bad luck turns up for adults too: a lost wallet (and replacing
your cards), an insurance claim refused, the internet going down, a
waiting list for an operation, a child who won't sleep, a teenager who
borrows the car and a rough patch that can end a relationship.

### Small inconveniences 🍍

The little things happen too: the last pineapple in the shop, a trolley
that only goes left, someone whose name has gone, a wave that wasn't for
you, saying "you too" to a waiter, a delivery "between 7 and 9", tubs with
no lids, scissors sealed in a packet, a wet sock, holding a door too
early, a second goodbye and a roll of tape with no end. Little is at
stake, though not everyone you cross forgets it.

### The giant snail 🐌

Once in a life, a snail the size of a bull parks across the high street. Coax
it away, report it, ride it or talk to it. If your lettuce goes wrong it
follows you home and fills the front garden, where a friendship can end nicely
and a falling-out with it can start a snail infestation. If you once adopted
Gordon the snail, having a quiet word with the big one may go a little
differently.

### The top hats 🎩

Once in a life, a man comes selling very tall top hats. It runs over four days:

1. Buy one (costs money), try to run off with one, turn him down or ask
   about them.
2. Half the street has one. Wear yours, buy one late, go without or wear a
   saucepan.
3. The hats start humming and growing.
4. He comes back to collect what's in them. Hand yours over for a few coins,
   send the lot into the sea, or try to keep yours.

A kept hat is an item: +1 on social rolls.

### The goose lodger

If the census goose comes in for tea and the roll fails, it **moves in**.
It isn't a pet and it pays for nothing: **−2 money every day**. It hogs the
bath, runs up bills, throws parties and eats your leftovers. It stays until
you get it out: the **Notice to Quit** card gives you three ways to try, and
the right choice on some other goose cards also sees it off, usually with a natural 20.

### The sentient toaster

One invention event can create Crumbles, a toaster with opinions. Adopt
it successfully and it becomes a helpful pet with its own events; fail
and it holds a grudge and sabotages you. Some grudge events give you a
chance to make peace.

---

## 19. Mutations

A few rare events mutate the character (most lives never meet one). Unlike [forms](#21-forms-werewolves-vampires-ghosts-gnomes-and-more),
mutations **stack**: a character can have gills, a third arm and a
second head all at once. Each works like a trait, with a good side and
a bad side, and each brings its **own option**: on about half of polls,
a mutant gets an extra 🧬 option from one of their mutations, whatever
the event is.

| Mutation | Rolls | Every day | Its option |
|---|---|---|---|
| Third arm | +1 health, −1 social | | Use your third arm |
| Gills | +1 health | +1 stress | Escape into the nearest water |
| Photosynthesis | −1 social | +1 money, +1 happiness | Stand in the sun and think about it |
| Precognition | +1 intelligence | +1 stress | Trust your vision of the future |
| Telepathy | +2 social | +2 stress | Read everyone's mind |
| Rubber bones | +2 health, −1 fitness | | Bounce your way through |
| Eye in the back of your head | +1 intelligence, +1 stress, −1 social | | Look behind you |
| Radioactive glow | +1 social | −1 health | Glow menacingly |
| Quills | +1 stress, −2 social | | Puff up your quills |
| A second head | +2 intelligence, −1 social | +1 stress | Let Gary decide |

Mutations only come from events during a life: a new life never starts
with one. Frogs and zombies can't get new ones (see
[Crossovers](#crossovers)). Gaining one earns **Mutant**; four at once, **Abomination**.

---

## 20. The shop and activities

These are votes **any player can start**, without waiting for an event.
They run for an hour alongside the day's poll and **don't use up a
day**.

- `/shop`: vote on one thing to buy or save up for (see
  [Shop items](#shop-items)), or "Buy nothing".
- `/home`: vote on moving house (see [Home](#home)), or "Stay put".
- `/activity`: vote on what to do: the gym (pay for a session, train
  with your membership, go for a run), look for a job (or ask for a
  raise, or hunt for a better one), a course (evening classes or the
  library), a night out (18 and over: a big one, or quiet drinks), a walk in the
  woods to Grizelda's altar (see [The altar of Grizelda](#the-altar-of-grizelda-)),
  hiring a henchperson (see [Henchpeople](#henchpeople-)), or, while
  injured, seeing to an injury (see [Injuries](#injuries)), or, while
  haunted, an exorcism (a professional for money, table salt,
  out-haunting the ghost or asking it to leave), [investing](#investing-),
  or, with car or house trouble, the garage or a builder.

Rules:

- A choice only happens if **more than half** of the votes pick it.
  Otherwise nothing happens.
- It rolls the dice like any other option, with the same modifiers
  and voting bonuses.
- Activities that cost money only show up when you can pay: a gym session
  or a big night out needs 10 money, an evening course 15, the cheap
  henchperson 10, the terrifying one 25, and a bonus for them 15. The
  free choices (a run, quiet drinks, the library) are always there.
- Only one vote of each kind can be open at a time.
- Each can be used once a day by default; an admin can set 0–3 with
  `/shoplimit`, `/homelimit` and `/activitylimit`.
- Activities lead on to other things: training regularly makes you a
  gym regular (fitness events), a course leads to an exam a few days
  later.

---

### Henchpeople 🫡

`/activity` "Help Wanted" hires a **henchperson** (one at a time), who
gets a name and **3 loyalty** to start. The expensive, terrifying one
costs more and starts more loyal; a bad hire starts less loyal. They
cost **2 money a day** in wages.

**They take the fall.** Whenever a roll is a **high failure or a
natural 1**, the henchperson takes the hit instead: you still pay the
option's costs, but the failure itself doesn't happen to you. Each time
costs them a point of loyalty, and at **0** they quit on the spot and
take **15 money** of petty cash with them.

On a natural 1 on a ☠️ deadly option, **they die in your place**
(earning **Took a Bullet for You**).

Keep them sweet: give them a bonus through "Help Wanted" (+1 loyalty,
up to 6), and handle their own events (a pay rise, a suspicious
five-year plan) carefully. You can also let them go.

## 21. Forms: werewolves, vampires, ghosts, gnomes and more

Everyone starts human, but some events change that. Each form has its
own events, and can usually be undone by the right event.

| Form | Every day | Bonuses | Special |
|---|---|---|---|
| 🧑 Human | | | Perfectly ordinary |
| 🐺 Werewolf | +1 stress | +2 on health rolls | On full moon nights nobody votes: the wolf decides |
| 🧛 Vampire | −1 happiness | +2 on social rolls | Never ages or dies of old age; heals slowly (1 a day); vampire hunters get closer the longer it lasts |
| 🐸 Frog | −1 social, −1 stress | | Lives in a pond: no wages, rent or spending, and only frog events happen. Can't get new mutations. Needs a kiss. The [witch](#16-the-recurring-cast) is one way to end up here |
| 🧟 Zombie | −1 health, −1 intelligence, −3 stress | +1 on health rolls | Never heals by itself; slowly falls apart. Can't get new mutations |
| 🐜 Miniature | +1 stress | −2 on social rolls | Thimble-sized: no wages, rent or spending, and only miniature events happen |
| 👻 Ghost | −1 happiness, −1 stress | +2 on social rolls | No wages or rent. Never dies of old age; heals slowly (1 a day). Can't get new mutations |
| 🤖 Robot | −1 health | +2 on intelligence rolls | Never heals by itself: only repairs help. Never dies of old age. Can't get new mutations |
| 🍄 Garden gnome | −1 stress, −1 social | | Can't move: no wages, rent or spending, and only gnome events happen. Never dies of old age. Can't get new mutations |
| 🖼️ Portrait | −1 stress, −1 fitness | | Hangs in the town museum: no wages, rent or spending, and only portrait events happen. Never dies of old age. Can't get new mutations |

**Being miniature** comes from the crazy scientist's shrink ray. Life
becomes a matter of climbing tablecloths for biscuits and fending off a
neighbour's cat (which can be deadly). The lights in the long grass lead
to [Thimbledown](#thimbledown-the-village-in-the-long-grass-). To grow
again, the scientist has to find you: that event gets likelier the longer
you've been small. If you have a partner, they may find you under a teacup
the next day. If you're friends with Gerald the hamster, he offers to
help with extra choices: dealing with the cat, getting to the biscuit,
fetching the scientist and riding in the beetle joust.

**Being a ghost** is usually a mistake by Death's work experience boy, or a
Phoenix Amulet comeback. Life goes on around you, with some haunting,
an estate agent and a territorial dispute. To come back you need to finish
some unfinished business, however small; the letter about it gets likelier
the longer you've been dead. So does the exorcist, and she can be deadly.

**Being a robot** comes from letting Big Sue "do the lot" when she sees your
injury (this clears it), from a natural 1 when you only wanted the sore bit
done, or from a suspicious free trial. A robot at 90 health or less can use
`/activity` for a service: the full one costs 15 money (more in later life),
and the other two are free. The kitchen appliances treat you as family. Your
original parts turn up sooner or later. Watch out for the scrap man, who can
be deadly.

**Being a garden gnome** happens if you stand in for a missing gnome at the
village fete, or if Grizelda (at −3 or lower) decides that her lawn lacks
something. You spend your days dealing with pigeons, moss, gnome-nappers and
the lawnmower, which can be deadly. The ways out are winning Best Kept Lawn
or being dropped.

**Being a portrait** happens when a visiting painter puts too much of you
into her work, or when Maurice tries out his new frame. The other paintings
come alive after closing time, and a restorer with a shaky hand can be
deadly. You can climb out, or find somebody who would rather be a painting.

If you have a partner, they may come and find you the day after any of these
changes. Some time after turning human again, the old life may catch up with
you once more. Each of the four has its own achievement for getting back.

Being two different creatures in one life earns **Shapeshifter**.

---

## 22. Away from home

Most of a life happens at home, but a couple of rare events (a few lives in
every ten) can whisk the character off somewhere else for a while. While they're away:

- **Only that place's events happen.** Everything at home waits: no
  home events, no meltdowns, and `/shop` and `/activity` have nothing
  to offer. Follow-ups due at home may run out while you're gone
  (except where time stands still: Lintwold, 1987, Sub-Basement 9 and
  the mushroom dream, where they wait for you).
- **The place works like a trait**, shown in the status: it changes
  some rolls and does something every night.
- The status and the day's results say where the character is, and
  when they get back.

### Going back 🧳

Every place is first found by chance, so a life may never see it. Once
there, the character knows the way back for the rest of that life, and
`/activity` can offer a trip. You get home the same ways as before, and
there's an extra "welcome back" event waiting.

| Trip | Needs, besides having been there | Costs |
|---|---|---|
| Flumpania | 18+, not wanted by anyone | a big ticket (25) |
| Lintwold | still living in the home with the wardrobe (moving loses it) | nothing |
| Galactic Services | a saucer, and knowing how to fly it | fuel (10) |
| 1987 | 18+ | a round (10) |
| Thimbledown | being miniature | nothing |
| The Goose King's Court | standing of +4 or better with the geese | a loaf (10) |
| The SS Second Helping | 18+ | a huge ticket (50) |
| The toadstool dream | 18+ | nothing |

Prices are for under 25s, and half as much again from 25.

**The saucer** appears in the shop only once you've been to Galactic
Services *and* learned to fly one. It costs 200 (to buy, or save up
for), and 2 a day to run. With it, you can also fly yourself home from
Galactic Services.

### The Grand Duchy of Flumpania 🦢

Nod off at the airport (**The Wrong Flight**) and you may wake up in
Flumpania, a tiny country of three words, soup and a swan in charge.
Most choices on that first day leave you there; only a successful
"Demand a flight home" (or losing the election to the swan) sends you
straight back.

- Being a foreigner: **−2 on social rolls**, but the slower pace takes
  **1 stress off** every night.
- **Life at home carries on without you.** Your job at home pays
  nothing while you're away, and after **5 days** it's given to someone
  else. If you have a partner or children at home, you miss them:
  **+2 stress and −1 happiness** every night.
- Rent and bills at home still have to be paid.
- You can find **a job abroad** (the Royal Soup Kitchen). It pays while
  you're in Flumpania, but stays behind when you go home.
- **The visa lasts 8 days.** When it runs out you choose: fly home,
  take the citizenship test, or overstay and hope (8 more days if it
  works, deported home if it doesn't).
- Pass the citizenship test and you become a **Flumpanian citizen**
  (+1 on social rolls): no visa ever runs out again, and you can stay
  for good.
- Every so often, from your second day, the **airport desk** offers a
  way home: buy a ticket, stow away with the turnips, or stay a little
  longer.
- Learning the language gives **Speaks Flumpanian** (+1 on social and
  intelligence rolls, for life), and beating the swan in the election
  makes you **Grand Duke of Flumpania** (+1 on social and happiness
  rolls), at least until the swan stages a coup.

### Lintwold, the land behind the coats 🧥

Push too far into the back of the wardrobe (**The Back of the
Wardrobe**) and you may come out in Lintwold: grey hills of lint, lost
socks, mothball bandits and a Moth Duchess. Walking in or taking a
torch always gets you there; shutting the door or sending the pet in
first only does if it goes wrong.

- **You're stuck.** The way out (**A Crack of Light**) doesn't show
  itself until you've been there **5 days**, so expect about six events
  in Lintwold. After that it turns up most days, and an escape attempt
  can still fail.
- **Time stands still at home**: no ageing, no wages, rent, family
  costs or spending, and follow-ups at home wait for you.
- Being lost: **−1 on intelligence rolls** and **+1 stress** every night.
- There's **no sun**. A character with photosynthesis wilts: **−4 health
  every night**, no overnight recovery, and the sunshine money and
  happiness stop. Find the way out quickly, or it can kill.
- Win over the Moth Duchess and she draws you **a map**, which gives
  an easy way out when the light appears.
- Finding the way home earns **Back Through the Coats**.

### Galactic Services, the service station at the end of the universe ⛽

Some alien events can go very wrong and leave you behind at **Galactic
Services**: a motorway service station the size of a moon, with a mall,
a food court of four hundred cuisines, toilets with optional gravity and
a mascot called Pump-Pump. It happens on a natural 1 when you ask the
exchange student where they're really from, ask the little saucer for a
lift home, or stand in the stuck tractor beam. Sharing a lift in the
maroon saucer at the bus stop (**Going Your Way**) can strand you too: on
a natural 1 if you hop in, or any high failure or natural 1 if you offer
to navigate.

- **Life at home carries on without you**, as in Flumpania: your job at
  home pays nothing and is given away after **5 days**, and a partner or
  children at home are missed (**+2 stress and −1 happiness** a night).
- Being a stranded stranger: **−1 on social rolls** and **+1 stress**
  every night.
- The **shuttle home** doesn't run until you've been there **3 days**.
  After that it turns up often, and you can queue, sneak on, wait for the
  next one or hand in an abduction loyalty card for a free ride (a good
  card helps there, and at the rewards desk).
- You can earn a little money doing odd jobs for the moth who runs the
  place, and the freezer aisle and the lost property office have things
  for people who came prepared.
- If you **can fly a saucer**, you needn't wait: the freezer aisle, the
  food court and the odd jobs card each offer a saucer to fly home, from
  the first day. A bad roll leaves you where you are.
- Getting home either way earns **Last Exit**.

### Thimbledown, the village in the long grass 🪡

A miniature character can follow the lights into the grass at the bottom
of the garden. Little folk live there, fight wasps, ants and beetles, and
use **buttons** as money.

- Being there: **+1 on fitness rolls** (on top of being miniature).
- **Life at home carries on**, as in Flumpania: a job at home is given
  away after **5 days**, and a partner or children are missed.
- Earn **a pocketful of buttons** by working, winning the beetle joust or
  trapping wasps, then spend them on a feast for the whole square.
- Charging the wasps with a darning needle is hard and can be **deadly**.
  Do it and live, and you're a **Hero of Thimbledown** for life (+1 on
  health rolls) with the **Small Hero** achievement. You only need to
  succeed once.
- After **3 days** the scientist comes looking. You can grow again and go
  home, go home still small, or hide and stay.

### 1987 🕺

There's a third door by the loos at the Dog and Duck (**The Other Door at
the Dog and Duck**). Walking in always takes you to 1987; propping it open
only does if it goes wrong. A natural 1 on "Own up and sing it again"
(**The Legend of the Dog and Duck**) sends you there too.

- **Time stands still at home**, as in Lintwold, and everybody is friendlier:
  **+1 on social rolls**.
- **What you do there comes back at home**, usually 3 to 12 days after you
  return:
  - A young **Mr Pemberton** is counting bins. Treat him well or badly and
    his opinion changes at once, and he brings it up again decades later.
  - **Open a savings account** and it has had a long time to grow.
  - Whatever goes in the mayor's **time capsule** comes out of it again.
- The cupboard home (**The Cupboard Is Humming**) opens after **3 days**.
- Getting home earns **Back from the Eighties**.

### Little Bracing Open Prison 🧺

Lose in court over a deckchair (**The Crown v. You**) and you're sent to a
prison with no bars, a low hedge and a lot of jam. Only adults (18 or over)
are taken to court, and paying up always keeps you out.

- **Life at home carries on without you**: the job at home is given away
  after **5 days**, and a partner or children are missed.
- Plenty of exercise: **+1 on fitness rolls**, but **+1 stress** every night.
- **The honest way out** is the parole board, after **3 days**. Going through
  the paperwork with your lawyer on visiting day can add an easy choice.
  Getting parole earns **Time Served**.
- **The other way out** is the tunnel. A success with the escape committee
  starts it, and it can be used from the second day. It earns **Handrail and
  All**, but Governor Thrupp will [hunt you](#wanted-) for it.

### The Goose King's Court 👑

The geese only send for people they feel strongly about. At a standing of
**6 or better** you may be invited; at **−6 or worse** you may be fetched.

- **Your standing with the geese decides how it goes**: **+2 on every roll**
  there at 4 or better, **−2** at −4 or worse. Every good or bad day at court
  moves your standing too.
- **Life at home carries on without you**, as in Flumpania.
- After **3 days** the king hears you, and you can ask to go home. A guest
  (standing 5 or better) can be made **Keeper of the Royal Bread** (+1 on
  social and happiness rolls, for life), which earns **Keeper of the Bread**.
  Somebody out of favour can beg for mercy: it ends the geese's hunt if they
  were after you, and mends your standing by 3.

### Muddle Junction 🚉

When the speaker says **All Change, Please**, your train may leave without
you. Four hundred passengers live on the platform, with a school, a kiosk
and a government.

- **+1 on social rolls** and **+1 stress** every night. **Life at home
  carries on without you**.
- Win the election and you're **Minister for Seating** (+1 on social rolls,
  for life), which gives you extra choices with platform two and with the
  train, and earns **Seat of Power**.
- **A train** does come, from the third day.

### The SS Second Helping 🛳️

First prize in the raffle is a cruise, and the ticket has no date for
coming home. Only adults (18 or over) win it.

- It's lovely: **+2 happiness** and **−1 stress** every night. It also costs
  **4 money** and **1 fitness** every night, and the job and the family at
  home are waiting, as in Flumpania. The danger is staying.
- From the second day a **port** may appear. You can walk off, take a
  lifeboat, talk the others round or stay another week.
- If your **money runs out**, you're put ashore at once, whatever you roll.
- Getting off earns **Dry Land**.

### Sub-Basement 9 🗄️

The lift at the council offices has more buttons than it should. If you
can't stop it, it lets you out in Sub-Basement 9.

- **Time stands still at home**, and it's **+1 stress** every night.
- To leave you need three stamps: **the green, the moss and the invisible**.
  Each has its own counter, and any success there gets you the stamp. With all
  three, **the Last Counter** sends you home. Handing over your own form or
  asking about your middle name always works; giving your stamps away only
  works if the roll does.
- If you're still short of a stamp after **6 days**, there may be a fire
  drill, and the stairs are open to everyone.
- Being Officially Deceased helps: **+1 on every roll** down there, and an
  easy way to get the invisible stamp.
- Getting out earns **In Triplicate**.

In all six, if you try to leave and fail, you get another chance **2 days
later**. If you choose to stay, it's **3 days later**.

### The frozen town 🧊

A white cat with blue stripes and three blue eyes turns up once in a while.
Stroke it, feed it or follow it and you faint, and wake with the whole town
under ice. You can try not looking at its eyes: if that works, you stay home.

- Time stands still: no ageing, no bills and nobody notices you're gone.
- −1 on rolls that check health, and a little stress every day.
- After 3 days you can find the cat again at the end of the pier. If you don't
  get home, you can try again 2 days later.
- Feeding the cat on the way in, or owning the forever-warm pebble, gives you
  an extra way out.

It happens once in a life.

### Away with the mushrooms 🍄

Once in a life, a grown-up (18 or over) may come across **The Ring of
Four Mushrooms** in the woods. The channel picks one to eat:

| Mushroom | A good roll | A bad roll |
|---|---|---|
| Red with white spots | Fitter and healthier, and **Pumped** | Loses health. ☠️ A natural 1 kills |
| Blue | Much cleverer, and **Inspired** | Stress, and **Paranoid** |
| Yellow | Happier, less stressed, and **Golden** | Less sociable, and **Smells of fish** |
| Purple | A little happier, and off into the dream | Stressed, and off into the dream anyway |

The **purple** one always starts a trip, whatever the roll. It is one
story told over the next polls: **Auntie Spore**, then either **Mr
Teaspoon's ferry** (if that went well) or **the Court of Odd Socks** (if
it didn't), then **the Duke of Elbows' wedding**, and at last **His
Dampness, the Grand Cap**, who can send you home.

- **It's all one afternoon**: no ageing, no wages, rent or family costs,
  and follow-ups at home wait for you. Nobody welcomes you back, because
  you never left.
- Help from earlier in the dream pays off at the end: a good turn for Mr
  Teaspoon, or a success at the wedding, each adds an **easy** choice
  with the Grand Cap.
- Every choice with the Grand Cap gets you home. A success also leaves a
  **slightly open third eye**: +1 on intelligence rolls and more
  supernatural events, for life.
- If the story is ever lost (nobody votes for a week), **Adrift in the
  Purple** turns up and any choice wakes you.
- Meeting the Grand Cap earns **Tripped the Light Fantastic**.

---

## 23. When things collide: crossovers and reactions

The game's systems don't live in separate boxes. When two of them meet,
something extra happens.

### Crossovers

While both halves are true, rolls on the matching options get a bonus
or a penalty, shown with its reason like any other modifier. Some also
make a kind of event turn up more often.

| When | What happens |
|---|---|
| 🔮 Precognition, and you've met your rival | +2 on events with the rival |
| 🔮 Precognition | +1 on crises and travel mishaps |
| 🧠 Telepathy, with a lover on the side | +2 on affair events (you hear your partner coming) |
| 🧠 Telepathy, with a partner | +1 on relationship and dating events |
| 👁️ An eye in the back of your head, and a rival | +1 on events with the rival |
| 👀 Any mutation, and you've met the neighbour | −1 on events with the neighbour, and neighbour events are 1.5× as likely |
| 📸 Two or more mutations | +2 on internet fame events, which are twice as likely |
| 🧛🌿 A vampire with photosynthesis | −2 on anything that checks health |
| 🧛✨ A vampire who glows | −2 on vampire events (the hunters can see you) |
| 🐺🦔 A werewolf with quills | +2 on werewolf events |
| 🐟 Gills, in Flumpania | +1 on Flumpania events |
| 🐺 A werewolf | −2 on pet and animal events |
| 🧟 A zombie | −2 on relationship, dating and affair events |
| 🧛 A vampire with a partner | +1 on relationship and affair events, and affairs are 1.5× as likely |
| 👻 A ghost | +2 on supernatural and haunted manor events, −1 on relationship, dating and affair events (you keep falling through the sofa). Supernatural events are 1.5× as likely, and ghost events 8× |
| 🤖 A robot | +1 on gadget, sentient toaster and robot events, and −2 at the baths, by the sea and in the weather. Gadget events are 1.5× as likely, and robot events 8× |
| 🍄 A garden gnome who has met the neighbour | +2 on events with the neighbour, who approves of a tidy lawn |
| 🐸 A frog, with the Frogs at +4 or better | +2 on frog events |
| 🐾 Depressed, with a pet | +2 on depression events |
| ❤️ Depressed, with a partner | +1 on depression events, and relationship events are 1.5× as likely |
| 🧙 Depressed, and the mentor likes you (+2 or more) | +1 on depression events |
| 🧙 Gone mad, and the mentor doesn't dislike you | +2 on strange mood events |
| 😈 Gone mad, and you've met the rival | −2 on events with the rival, and cast events are 1.5× as likely |
| ✈️ In Flumpania, with a partner back home | +1 on affair events |
| 🎸 Signed to a record label (a perfect, loudest-ever garage gig) | +1 on relationship, dating and affair events, plus a daily wage |
| 🐸 Stolen witch powers, and you've met your rival | +2 on events with the rival |

Frogs, zombies, ghosts, robots, gnomes and portraits **can't get new
mutations** (too small, too dead, or not made of the right stuff): mutation events don't turn up for them, and any mutation an
event would give is lost. Mutations they already had stay.

### Extra choices and different words

Not every meeting is a number. Some add a choice, a whole event or a
different telling of what happened:

| When | What happens |
|---|---|
| 🌊 A flood, with gills | Swim down and save your things |
| 🌊 A flood, as a vampire | Running water gets in the way of bailing |
| 🔥 A fire, with a third arm | Be a one-person bucket chain |
| 🔥 A fire, with a henchperson | Send them in for the photo albums |
| 🐌 Snails, with photosynthesis | They mistake you for a lettuce (its own event) |
| 🗣️ A rumour, with telepathy | Read the gossips' minds |
| 🗣️ A rumour, as a werewolf | The next rumour may be a true one (its own event) |
| 🪿 A goose lodger, wanted by the geese | The lodger has been passing them notes (its own event) |
| 🪿 A goose lodger, as a vampire | It was never invited in, and doesn't care |
| 😈 Pib, and someone hunting you | Let Pib answer the door at an ambush |
| 😈 Pib and a goose lodger | The two freeloaders team up |
| 😈 Pib and a henchperson | A quarrel over whose job the mischief is |
| 🩹 An injury, with rubber bones | The physio has a strange time |
| 🐜 Miniature, with quills, a glow, rubber bones, a third arm or gills | New choices or words for life at thimble size |
| 🐜 Thimbledown, with witch powers | Frog the wasp queen, and see how big a frog is from there |
| 🧥 Lintwold, with photosynthesis | **You wilt**: −4 health every night, no overnight recovery, and no sunshine money or happiness. It can kill |
| 🧥 Lintwold, as a werewolf | No time passes, so there's no full moon (its own event) |
| 🦢 Flumpania, with telepathy | Read the swan's mind |
| 🦢 Flumpania, as a zombie | Customs asks whether you're perishable (its own event) |
| 🗿 Grizelda's favourite, liked by the llama cult | She finds out about the llama (its own event) |
| 🧛 A vampire with a gym membership | A flex-off at a mirror you don't appear in (its own event) |
| 🐺 A werewolf, with the neighbour or a pet | The neighbour has been logging the howls; the pet makes you pack leader (their own events) |
| 🐺 An old werewolf | Howling with false teeth (its own event) |
| 🧟 A zombie, at work or at home | Employee of the month for never taking lunch; the fridge offers to store your arm (their own events) |
| 🐸 A frog | Apologise to the witch in ribbits, or move into your hot tub (their own events) |
| 🧹 Witch powers | Frog the shopkeeper or librarian who's hunting you; your little brother wants a turn |
| 🚗 A car you can drive, while wanted | A getaway at an ambush. It only buys time |
| 📱 Going viral, while wanted | Your hunters have seen it: +15% ambush chance |
| 😈 Pib and a partner | A turf war over the sofa (its own event) |
| 👶 Children, and quills or a record deal | The baby takes after you; the children find your posters (their own events) |
| 🫡 A henchperson | Your little brother says he was there first (its own event) |
| 🎟️ A season ticket and a second head | That's two seats (its own event) |
| 🤡 The clown and Gary | He's sure it's a government camera (its own event) |
| 🌳 The talking tree, during a rumour | It knows who started it |
| 🍄 The mushroom ring, with a second head | Give each head its own mushroom |
| 🍞 A fire, with the toaster | Loyal Crumbles raises the alarm; with a grudge, it may have started it (its own event) |
| 😈 Pib, after an offering to Grizelda | The two compare notes about you (its own event) |
| 😈 Pib, when a voter is possessed | The results say Pib did it |
| 🏃 A chase, with a car, a third arm or as a werewolf | Extra ways to get away |
| 🤯 A meltdown, with witch powers | Somebody is going to hop |
| ⛽ Galactic Services, as a rock star or with a third arm | The aliens have notes on your single; work three tills at once |
| 🪿 Afraid of animals, with a goose lodger | **+2 stress every night** |
| 🐺 A werewolf's full moon | The change heals one injury |
| 🌊 A flood, with a car | Catch it as it floats past |
| 🔥 A fire, and the neighbours | If they like you (+4 or more), buckets; if they don't (−4 or less), deckchairs (their own events) |
| 🤝 A best friend, when you're wanted | They try to hide you (its own event) |
| 🤝 A best friend, in a self-checkout meltdown | They hand you the right cushion |
| 🍞 A master baker, with a goose lodger | Bake it something worth moving for |
| 🤹 Juggling, with a third arm | Seven balls at the clown's birthday |
| 👵 Grown-up children, from age 68 | They argue about the thermostat (its own event) |
| 🎃 A zombie in October | Best costume (its own event) |
| 🎄 Pib in December | He has views on crackers (its own event) |
| 🐸 Witch powers on Friday the 13th | **+8 on every roll** (see Omens) |
| 🧟 A zombie's meltdown | You lose your head (its own event) |
| 🐸 A frog in Flumpania | Mistaken for royalty. A frog anywhere else away from home is posted back |
| 🧛 A vampire at Galactic Services | Take every night shift |
| 🐺 A werewolf | Asked to make up numbers at sports day (its own event) |
| 🧠 Telepathy on jury duty | Listen to what the swan is thinking |
| 🐟 Gills in a flood | Have a word with whatever's swimming about |
| ✨ Glowing in a power cut | Be the lamp |
| 🍰 A master baker and Grizelda | A cake for the altar (its own event) |
| 💪 A gym member with an injury | The Gym Chads carry you to the physio (its own event) |
| 🦙 The cult likes you (+4), in Lintwold | The llama is offended (its own event) |
| 🍞 Pib and Crumbles | Crumbles won't have him in the kitchen (its own event) |
| 🛸 A saucer pilot stuck at an airport | Fetch your saucer |
| 😈 A rival, when you've changed form | They copy it, badly (its own event) |
| 🎄 A vampire in December | Garlic in the stuffing (its own event) |
| 🧛 A vampire and a passport photo | Send in the empty chair |
| 🌿 Photosynthesis in July and August | A very good July (its own event) |
| 🌀 Gone mad at the election hustings | Stand up and say what the walls told you |
| 🧟 A zombie with a henchperson | They carry the bits (its own event) |
| 🧟 A married zombie | Where does "till death" stand? (its own event) |
| 🧛 A vampire student | Night classes (their own event) |
| 🏺 Any strange mood artefact | Grizelda wants it: hand it over (+3 favour) or refuse (its own event) |
| 🍰 A master baker in a strange mood | Give them the kitchen: **The Cake That Never Goes Stale** (+2 on happiness and social rolls) |
| 🛸 A saucer pilot's bucket list | One more lap of the moon (counts as a dream) |
| 🤝 A best friend, when you change form | They take it far too well (a reaction event) |
| 🎸 A rock star in old age | The comeback tour (its own event) |
| 🧪 A mutant who has met Doctor Sprocket | They want to study you (its own event) |
| 🪿 A goose lodger in December | Nobody mentions what's usually for dinner (its own event) |
| 🍰 The never-stale cake | You may finally cut it in a meltdown, and the Gym Chads want a cheat day (their own events) |
| 🍞 A sentient toaster in a power cut | Comfort Crumbles |
| 🐹 Gerald as your friend, in a flood | They have a very small boat (its own event) |
| 🧛 A vampire with a car | Night drives (their own event) |
| 🤝 A best friend at your wedding | The best man speech |
| 🐸 A student with witch powers | A very tempting invigilator (its own event) |
| 🪦 Once declared dead, at polling day | Call in the dead vote |
| 🐸 Friendly frogs (+4), in a house fire | The pond turns up, spitting (its own event) |
| 🏛️ A councillor with a goose lodger | It wants planning permission for a nest (its own event) |
| 🏛️ A vampire councillor | Surgery at midnight (its own event) |
| 🏛️ A councillor who has met Gary | He looks into your expenses (its own event) |
| 🌳 Madam Elvira as your friend, at your campaign launch | Take her on as your adviser |
| 🎸 A depressed rock star | The sad album, which lifts the gloom (its own event) |
| 🤡 A friendly clown, in a meltdown | Balloon animals (its own event) |
| 🏃 A chase, when very fit (70+) | Simply outrun them |
| 🐸 Witch powers with grown-up children | A word about the green grandchild (its own event) |
| 🐺 A werewolf licensed as a dog | Just renew it, at a discount |
| 🧛 A vampire and the shadow permit | Ask for a refund |
| 🛸 The street won the war, and you're wanted | The neighbours charge out with bin lids (its own event) |
| 🪦 A rock star once declared dead | Sales have never been better (its own event) |
| 🧩 The big stories | Rubber bones help in the heist; vampires, telepaths and rock stars campaign their own way; a zombie gets on with the manor's ghost; Pib can arm both sides in the street war |
| 🎸 A signed rock star and the llama cult | Play them a humble song, sneak onto the leaflets or quit the band for the llama. Fans follow you to your duties, and if the cult is hunting you it finds you more easily (+10% ambush chance) |

### Reactions

When something big happens, the people around the character notice.
After any of these, there's a 60% chance that someone reacts the next
day, as a follow-up event:

| What happened | Who may react |
|---|---|
| A new mutation | Your partner, your rival or the neighbour |
| Becoming a werewolf, vampire or zombie | Your partner or the neighbour |
| Going mad after a strange mood | Your mentor (who can bring you back) |
| Depression setting in | Your partner or your best friend (both can ease it) |
| A stress meltdown | Your partner or your rival |
| Losing your job | Your parents, if you live with them |
| Taking a lover on the side | Your partner (unless it's an open relationship) |
| Coming home from another place (but not from prison) | Your partner |

Only people the character actually has (and has met) can react. If
several big things happen on one day, the first one in this list wins.

---

## 24. Which events turn up

There are over 2,000 event cards in over 90 categories: school,
college, work, weird jobs, money madness, relationships, dating
disasters, affairs, family chaos, friends, neighbours, home life, pets
and animals, food disasters, travel mishaps, sports, internet fame,
celebrity encounters, bureaucracy, crisis, inventions, freak
accidents, daredevil stunts, the supernatural,
aliens, time travel, mutant spiders, the sentient toaster, the frog,
werewolves, vampires, zombies, fitness, depression, moods, strange
moods, the recurring cast, old age (the last act), the epic chains (the
heist, the council election, the inherited manor, the song contest, the
roundabout, the secret letters, the appliances' march), factions, mutations,
meltdowns, close shaves, everyday ailments (bugs, toothache, wobbly ladders: the
quickest ways to lose health), seasonal events, and the places away from
home: Flumpania and Lintwold. There is also everyday life about town:
allotments, the seaside, buses and trains, the weather, the museum,
amateur dramatics, the village fête, the charity shop, the swimming
baths, local radio, hairdressers, waiting rooms, camping, the post
office, weddings, the pub, the funfair, gadgets, the park and DIY.

First, if stress is 80 or more, the day may be a
[meltdown](#13-stress-meltdowns) instead. Otherwise the bot picks
an event at random from the ones that **can** happen:

- **Age**: many events only happen at certain stages of life.
- **Situation**: some need a job, a partner, a child, money, a certain
  home or a past event (you can't get divorced if you're single).
- **Form**: creature events only happen to that creature.
- **Place**: away from home, only that place's events happen (see
  [Away from home](#22-away-from-home)).
- **Season**: a few events only happen at a certain time of year.
- **Once-only** events never come back.
- An option is only offered if the character can take it (enough money,
  the right situation). Every event keeps at least two free options.
- The **last 5 events** aren't repeated unless there's nothing else.
- Older repeats are rarer too: an event seen yesterday is only **a tenth
  as likely**, slowly back to normal over **40 days**. An event of the same
  kind as one in the last **3 days** is **half as likely**, so days vary.
- An event that **follows from something the character did** is at least
  **twice as likely** as it would be, and more so every day the past stays
  quiet (up to six times), unless it has turned up lately. After **6
  days** with nothing from the past, the next event is one that follows
  from it, if there is one.
- Some events bring up **a real day of this life**, by name, with what the
  channel picked: a plaque for a triumph, or a bus stop that won't let a
  disaster drop. Each day is only brought up once.
- A **follow-up** that is due always comes first.

**Epic chains** are big stories told over several polls in a row, each
once a life: **the heist** (pull off a ridiculous robbery), **running
for the council** (campaign, debate, survive a scandal, win the count)
and **the inherited manor** (a crumbling house, its ghost and its
secrets). What you pick early on (an inside man, a slogan, a ghost made
friendly) opens better options later, and a failure can send the story
somewhere worse instead of ending it. Each has its own achievement.

A fourth story only starts by accident: give the aliens a glowing review of
your abduction and roll a natural 1, and they all move into your street.
**The street war** is about a dozen polls long. The street and the aliens
fall out over a topiary swan, and you pick a side (the street, the aliens, a
peace summit or neither). Someone eventually finds your five-star review, and
if you're blamed for it, the blame follows you to the ending. Both sides
take hostages, there is a battle, and then the morning after decides how it
ends: a street party (peace), the aliens leaving, the street becoming an alien
embassy, or an uneasy standoff. Peace earns an achievement.

Four more long stories can turn up once in an adult life. Each can be
turned down on the first day, and each has an achievement:

- **The Little Bracing Song Contest** (about 8 polls). Pick the song, the
  backing singers, the outfit and how you treat the rivals: whatever you
  get ready opens better options on stage. In the final, eight factions
  each give points by their **real standing** with the character: 12 at
  +8 or better, 10 at +4, 7 at +1, 5 for a stranger, 2 down to −3 and
  nothing below that. Every 6 points above (or below) what eight strangers
  would give is **+1 (or −1)** on the last roll, up to ±4. The winner hosts
  the next one, and a natural 1 earns an achievement of its own.
- **The middle of the roundabout** (about 9 polls). Take one companion
  from the people the character has met, and food, a map or a rope. Bad rolls
  lose supplies and send the companion home. Failing near the end
  still leaves one more try.
- **Dear Mr Pemberton** (about 5 polls). Once the character knows both Doreen
  and Mr Pemberton, she may ask for help with an anonymous letter, and
  then he asks for help with the reply. A lie in a letter has to be kept
  straight, or owned up to, later on.
- **The night the appliances left** (about 7 polls). The kitchen has gone
  to see the sea. Join the march, lead it or talk them home: the choice
  opens different ways through the talks. A pet toaster argues for you, and
  a toaster with a grudge is in charge of the march, where the grudge
  can be ended.

What makes an event **more likely**: its own weight, the character's
personality, traits, items, moods, spells and mutations, the season,
and the current [want and fear](#15-wants-and-fears) (events that could
make them happen are three times as likely).

---

## 25. Omens, seasons and crazy days

### Omens

Some days have an omen: a bonus or penalty on that day's roll. About
1 day in 5 gets a random one (a black cat −1, a four-leaf clover +2,
lucky socks +1, a broken mirror −2...). Rare **wild** omens (⚡) are
huge and ignore the ±5 cap: a cursed doll −5, every mirror in town
breaking −4, the pigeons bowing +4, a shooting star +5.

A few events earn the next day an omen. A natural 20 on "Write a happy
poem" in The Poetry That Brought the Rain gives the next poll a double
rainbow (+1).

Special dates always have their own omen:

| Date | Omen |
|---|---|
| 1 January | New Year's Day, +3 |
| Friday the 13th | −2 (with witch powers, ⚡ **+8** instead, shop and activity rolls too) |
| 14 February | Valentine's Day, +1 |
| 29 February | Leap day, ⚡ +4 |
| 17 March | St Patrick's Day, +2 |
| 1 April | April Fools' Day, +1 |
| 21 June | Midsummer, +1 |
| 31 October | Halloween night, −3 |
| 5 November | Bonfire Night, −1 |
| 25 December | Christmas Day, +2 |
| 26 December | Boxing Day, −1 |

### Seasons

The real-world date makes some kinds of event more likely:

| Season | When | More of |
|---|---|---|
| ❄️ Deep winter | January and February | home life, crisis |
| 💘 Valentine's week | 8–15 February | dating disasters (×3), relationships |
| 🌷 Spring fever | March to May | dating, pets and animals, neighbours |
| ☀️ Summer holidays | July and August | travel mishaps, sport |
| 🎒 Back to school | September | school, college |
| 🎃 Spooky season | October | supernatural, werewolves, vampires, zombies, frogs, aliens |
| 🎄 Festive season | December | family chaos, relationships, home life, food disasters |

### Crazy days

On a crazy day there's a **new poll every two hours** from 09:00 until
01:00 the next morning, so the life races ahead. Friday the 13th,
Halloween, New Year's Eve and April Fools' Day are always crazy; any
other day has about a 1 in 30 chance. The bot warns you the day before.

---

## 26. Community tokens: vetoes and lucky rerolls

Turnout earns tokens. Every **5 days in a row** with at least 3 voters
gives the community a token, up to **3** at once. A token can be spent
in two ways:

- **Veto** (the red "Veto this event" option): if it wins the vote, a
  token is spent, the event is thrown away and a new one is drawn
  straight away. No day passes.
- **🍀 Lucky token**: if at least **half of the day's voters** press it
  and the roll is a failure, a token is spent and the dice is rolled
  again. The better result counts. If the roll succeeds, the token
  isn't used. Press it again to take your request back.

A few special events can't be vetoed or rerolled.

Players can also **donate** their own tokens to the community: 3
personal tokens become 1 community token (see below).

---

## 27. Personal tokens, favour, blessings, curses and hexes

Besides the community's tokens, every player earns **their own**.

**Earning them**: every 10 things you do in the game earns a token, up
to 3 at a time. Each poll vote counts, and so does each shop or
activity vote, and opening one. Personal tokens belong to the current
life: when it ends, everyone starts again from nothing.

**Spending them** with `/token`:

- One token action a day per player.
- Only players who have voted in this life can spend tokens.
- Everything is announced in the channel with your name.
- `/token status` shows your tokens and the character's favour
  (only you see it).

### Favour

The character has feelings about every player, from −5 to 5. Kind
actions raise it and mean ones lower it.

| Favour | Called | Effect |
|---|---|---|
| −5 to −4 | Can't stand you | Your vote counts half; three times as likely to be possessed |
| −3 | Wary of you | the same |
| −2 to −1 | Not keen | |
| 0 | Neutral | |
| 1 to 2 | Likes you | |
| 3 to 4 | Trusts you | You win ties |
| 5 | Adores you | You win ties |

### Blessings and curses

Spend a token to put a spell on the character. It works like a trait
for a few days, and only one of each spell can be on them at a time.
A **blessing** raises your favour by 1; a **curse** lowers it by 2.

| Blessing | Days | Effect |
|---|---|---|
| 🧦 Lucky Socks | 3 | +1 on happiness, health, social and intelligence rolls |
| ✨ Glowing Skin | 3 | +2 social rolls; +1 happiness a day |
| 🎬 Main Character Energy | 2 | +1 social rolls, +2 happiness rolls |
| 🧠 Big Brain Week | 3 | +2 intelligence rolls |
| 🥘 Iron Stomach | 3 | +2 health rolls; more food disasters |
| 🧘 Inner Zen | 3 | −2 stress a day |

| Curse | Days | Effect |
|---|---|---|
| 🫧 Eternal Hiccups | 3 | −2 social rolls, −1 intelligence rolls |
| 🧈 Butterfingers | 3 | −2 health rolls, −1 fitness rolls; more food disasters |
| 🌧️ Personal Raincloud | 3 | −1 happiness rolls; −2 happiness and +1 stress a day |
| 🐈‍⬛ The Black Cat | 2 | −1 on happiness, health, social and intelligence rolls |
| 🗯️ Oversharing | 3 | −2 social rolls; +2 stress a day; more dating disasters |
| 💸 The Leaky Wallet | 3 | −3 money a day; more money madness |

**Curses can backfire.** A natural 20 on the day's roll breaks every
curse on the character and sends it back: each caster loses **all**
their tokens and 1 more favour.

### More ways to spend a token

| Command | What it does | Favour |
|---|---|---|
| 📣 `/token loud` | Your vote counts **twice** in today's poll | −1 if what you shouted for wins and then fails |
| 💰 `/token sponsor` | Back an option by its letter: if it wins, its roll gets **+1** (at most +2 from every sponsor together). Not the veto | +1 if it succeeds, −1 if it fails |
| 🍼 `/token name` | Pick the name of the next partner, baby or pet (up to 24 letters) | +1 when the name is used |
| 🕯️ `/token exorcise` | You can't be possessed today, and the newest curse on the character is lifted | +1 if a curse was lifted |
| 🎁 `/token donate` | Turn **3** of your tokens into 1 community token (only while the community has fewer than 3) | +2 |

### Hexes: tokens against other players

`/token hex` spends a token on **another voter** instead of the
character. Only players who have voted in this life can be hexed.

| Hex | What it does |
|---|---|
| 👻 Possess | Their vote is turned round in today's poll, like the possessed voter |
| 🤐 Mute | Their vote doesn't count in today's poll |
| 🔀 Swap | Your vote and theirs swap places in today's poll |
| 🦝 Steal | Roll a D20 straight away: **11 or more** takes one of their tokens; less and you're caught, and they keep your token as payback. If they have none, your token is wasted |

- Possess, mute and swap land when today's poll closes, before the
  random possessed voter is picked. A player who exorcised themselves
  today can't be possessed by a hex either.
- Each player can only be hexed **once a day**.
- **Revenge**: whoever is hexed can hex the attacker back **for free**
  for the next 2 days. `/token status` shows who you can take revenge
  on. It still counts as your one token action that day.
- Your own voter stats always count the vote you really made.

### Voter awards for tokens

Token actions count towards the voter awards at the end of a life: the
guardian angel (blessings), the menace (curses), the one hoist by their
own petard (curses sent back), the kingmaker (loud voices that won),
the patron (sponsored options that worked), the godparent (names
picked), the exorcist (curses lifted), the philanthropist (tokens
donated), the troublemaker (hexes cast) and the punching bag (hexed
at least twice).

---

## 28. Death, epitaphs and the next life

The character can die from:

- a ☠️ deadly option on a natural 1
- health reaching 0 during an event
- health reaching 0 overnight: "worn out by stress" (stress 80+),
  wilting in Lintwold, or their health simply giving out
- old age, from 75, likelier when frail (vampires never die of old age)
- a zombie falling apart
- a **freak mishap**: something daft, like a falling piano, a grape or a
  gang of geese, but never without a warning (see below)

...unless they own **the Phoenix Amulet**, which undoes one death of any
kind (see [The Phoenix Amulet](#the-phoenix-amulet-)).

### The life story 📖

When a character dies, the death card is followed by their **life story**:
a few paragraphs about who told the life, what they were like, their
finest and worst moments, the quirks they picked up, who they leave
behind and how it ended. It's made for screenshotting.

### Close shaves 🕯️

Any night there's a small chance (0.4%) that something daft **nearly**
ends the life. The results say what it was, and from then on the
character is **on borrowed time**: each night there's a **4%** chance
that the same thing comes back and finishes the job.

- The next day brings a chance to put it right. It can't come back
  before you've had that chance. If it goes wrong, or you'd rather not
  bother, another comes a week later, and more after that.
- Both chances are **twice as likely** at 40 health or less or 75 stress
  or more, and **half as likely** when fit (fitness 70+).

When they die:

1. The bot posts how the life ended, with its score, achievements and
   **voter awards**: the most influential voter (backed the winner most
   often), the most dedicated, the agent of chaos (voted for deadly
   options), the lucky charm (behind natural 20s), the jinx (behind
   natural 1s), fate's favourite, the guardian angel (most blessings),
   the menace (most curses), the one hoist by their own petard (most
   curses sent back at them), and the other
   [token awards](#voter-awards-for-tokens).
2. Everyone votes on the **epitaph**: a few choices, some written for
   this particular life. It's settled at the next poll time.
3. The life goes into the **hall of past lives** (`/hall`).
4. An admin runs `/start` for a new life, which **inherits**:
   - an [heirloom](#heirlooms), picked by the last character's best stat
   - a quarter of their money (up to 250), on top of the usual 50

Each new life gets a fresh random personality, a new want and fear, a
new recurring cast, and starts unknown to every faction. Personal
tokens and favour start again from nothing too. Mutations are never
inherited.

### The death collection

Losing is part of the fun. Every different way a life has ended in
your server goes into the **death collection** (`/deaths`): every
deadly option's fate, being worn out by stress, health giving out, old
age, falling apart as a zombie... Dying in a way no earlier life has
earns **A Fresh Way to Go**; dying exactly like the life before earns
**History Repeats Itself**.

---

## 29. Achievements and score

### Score

A life's score is:

- **1 point** per day lived
- **25 points** per achievement
- **1 point** per 20 money left at the end

### Achievements

`/achievements` shows how close the life is to each one it hasn't
earned yet ("Peak Fitness: 63/80") and gives hints for the ones that
need finding.

| Achievement | How |
|---|---|
| Born Lucky | Roll three natural 20s in five days |
| Walking Disaster | Roll three natural 1s in five days |
| Money Bags | Have 2000 money |
| Rock Bottom | Sink to 50 money in debt |
| Zen Master | Get stress down to 4 or less |
| Social Butterfly | Reach 90 social |
| Peak Fitness | Reach 80 fitness |
| Big Brain | Reach 90 intelligence |
| Living the Dream | Reach 90 happiness |
| Nine Lives | End a day alive with 5 health or less |
| Held Together with Tape | Have three injuries at once |
| Own Front Door | Get a place of your own |
| Corner Office | Earn 25 a day |
| With Great Power | Gain spider powers before turning 25 |
| Frequent Flyer | Meet the aliens three times before turning 25 |
| Hopeless Romantic | Go on three disastrous dates |
| Seen It All | Live through events from 26 different categories |
| Through the Fog | Come out the other side of a depression |
| Hive Mind | Three unanimous decisions in a row (3+ voters) |
| Fate's Plaything | Let fate decide ten times |
| Happily Ever After | Still married at 80 |
| Spinning Plates | Have three partners at once |
| The Harem | Have five partners at once |
| Took It to the Grave | Die with a secret lover nobody found out about |
| Full House | Have four children |
| Zookeeper | Have three pets at once |
| Friends Forever | Still have your best friend at 75 |
| Creature of the Night | Reach 100 as a vampire |
| Kiss and Make Up | Turn back into a human after being a frog |
| Rest in Paperwork | Turn back into a human after being a ghost |
| Warranty Void | Turn back into a human after being a robot |
| Off the Lawn | Turn back into a human after being a garden gnome |
| Out of the Frame | Turn back into a human after being a portrait |
| Shapeshifter | Be two different creatures in one life |
| Living Legend | Reach the age of 80 |
| Bucket List | Tick off 3 bucket-list dreams in old age |
| Gone Too Soon | Die before turning 25 |
| A Fresh Way to Go | Die in a way no earlier life in this game has |
| History Repeats Itself | Die exactly the same way as the life before |
| Mutant | Gain a mutation |
| Abomination | Have four mutations at once |
| Pillar of the Community | Be Honoured by a faction (standing 10) |
| Public Enemy | Be hated by two factions at once (−4 or lower) |
| Tantrum Spiral | Have three stress meltdowns in one week |
| Pressure Cooker | Have ten stress meltdowns in one life |
| Dreams Come True | Get thirty things you wanted in one life |
| Fearless | Conquer thirty fears in one life |
| Living Nightmare | Have five worst fears come true in one life |
| Legendary Artisan | Make an artefact in a strange mood |
| The Mood Took Them | Go mad when a strange mood fails |
| Naturalised | Become a citizen of Flumpania |
| Back Through the Coats | Find the way out of Lintwold |
| Got Away With It | Survive the last day of a chase without giving the loot back |
| Teacher's Pet | Become Grizelda's favourite |
| Thrice Smashed | Smash Grizelda's altar three times |
| Where Did the Pet Go? | Offer a pet at Grizelda's altar |
| Most Wanted | Be wanted by three hunters at once |
| Took the Stick | Beat the shopkeeper and take his stick |
| Goose King | Win single combat with the geese |
| A Demon Moved In | Get stuck in a rut long enough for Pib to move in |
| Exorcist | Get rid of Pib yourself |
| Not Today | Cheat death with the Phoenix Amulet |
| Took a Bullet for You | Have your henchperson die in your place |
| Everything Is Fine | Have two spreading disasters at once |
| Sold at the Top | Take bakery shares or the hamster fund out at twice what you put in |
| Snail Kingdom | Let the snails take over |
| Master Thief | Pull off the heist |
| Councillor | Win a seat on the council |
| A Life's Work | Fulfil the ambition the channel picked |
| Case Closed | Solve the mystery that puzzled the police |
| They Walk Among Us | Spot who has been swapped for an alien |
| X Marks the Spot | Dig up the buried treasure |
| Good Manners | Join the Order of the Left Spoon |
| The Lanyard | Get taken on by the council you went in to spy on |
| Chief of the Street | Win the war with the neighbours |
| Of the Household | Be welcomed into a vampire household |
| Ambassador to the Pond | Speak for the frogs |
| Of the Flock | Belong to the Lesser Llama |
| A Good Judge of Hats | Be right about the charming stranger |
| As Good as Your Word | Win the wager over the hedge |
| Nobody's Been Anywhere | Be there when the town goes quiet |
| Lord of the Manor | Settle the inherited manor and its ghost |
| Galactic Diplomat | End the war between the street and the aliens in peace |
| Maximum Points | Win the Little Bracing Song Contest |
| Nil Points | Get nothing at all from the public at the Song Contest |
| The Middle of Nowhere | Reach the middle of the old ring road roundabout |
| First-Class Post | Bring Doreen and Mr Pemberton together, one letter at a time |
| White Goods, White Horses | See the sea with your kitchen |
| Last Exit | Find your way home from Galactic Services |
| Back from the Eighties | Find your way home from 1987 |
| Time Served | Leave Little Bracing Open Prison the honest way |
| Handrail and All | Tunnel out of Little Bracing Open Prison |
| Keeper of the Bread | Be knighted by the Goose King |
| Seat of Power | Become a minister at Muddle Junction |
| Dry Land | Get off the SS Second Helping |
| In Triplicate | Get out of Sub-Basement 9 |
| Small Hero | Stand up for Thimbledown against the wasps |
| Tripped the Light Fantastic | Meet the Grand Cap and find the way back |

---

## 30. Commands

**For everyone**

| Command | What it does |
|---|---|
| `/status` | The character's stats, age, home, job, family, personality, traits and streaks |
| `/achievements` | This life's achievements, the closest ones still to earn (with how far along you are) and hints for the ones that need finding |
| `/story` | The choices that shaped this life so far, and the most recent events |
| `/recap` | How the life has gone since the last weekly recap |
| `/voters` | The voter leaderboard for this life |
| `/hall` | The hall of past lives: the best scores so far |
| `/deaths` | The death collection: every way a life here has ended |
| `/casefile` | What there is to work out: clues and suspects, the treasure map, the Order's tuts, the wager |
| `/gallery` | Everyone who has appeared in this life, with their pictures |
| `/token status` | Your own tokens and how the character feels about you (only you see it) |
| `/token bless` | Spend a token on a blessing |
| `/token curse` | Spend a token on a curse |
| `/token loud` | Spend a token: your vote counts twice today |
| `/token sponsor` | Spend a token: +1 to an option's roll if it wins |
| `/token name` | Spend a token: name the next partner, baby or pet |
| `/token exorcise` | Spend a token: you can't be possessed today, and the newest curse is lifted |
| `/token donate` | Give 3 of your tokens to the community as 1 community token |
| `/token hex` | Spend a token on another voter: possess, mute, swap or steal |
| `/predict` | Guess how the open poll's roll will go (see [Predictions](#predictions-)) |
| `/shop` | Start a shop vote |
| `/activity` | Start an activity vote |

A **weekly recap** is posted every Sunday at 18:00: how the stats
moved, the best and worst moments, achievements and the most active
voters.

**For admins**

| Command | What it does |
|---|---|
| `/start` | Start the game in this channel, or a new life after a death |
| `/name` | Give the current life a name and a picture or GIF |
| `/portrait` | Give a character (Pib, the rival, the partner...) a picture that shows on their polls |
| `/pace` | 1, 2 or 3 polls a day |
| `/shoplimit` | How many shop votes a day (0–3) |
| `/activitylimit` | How many activity votes a day (0–3) |
| `/nextday` | Close the current poll now |
| `/reset` | Wipe the whole shared life |

---

## 31. Quick tips

- **Agree when you can.** A unanimous vote is +1; a close split is −1.
- **Show up.** Three days in a row with 3+ voters is +1 on every roll,
  and every five days earns a token.
- **Save your tokens** for a deadly event or a roll that really
  matters.
- **Easy options** are safer; **hard** ones pay 1.5× but fail more.
  Daring characters like hard options; cautious ones prefer easy.
- **Watch the stress.** At 80 it costs 2 on every roll and 3 health a
  night. Pets, friends and hot tubs help.
- **Keep some money.** Being broke is a penalty on money rolls, and
  debt drags happiness down towards depression.
- **Friends matter.** Social 70+ softens bad days; under 25 you get
  lonely.
- **Keep training.** Fitness fades; 70+ means better health rolls and
  faster healing.
- **Deadly options** only kill on a natural 1, but it's always 5%.
- **Aim for the want, dodge the fear.** Both are on every poll, and
  getting the want is +10 happiness.
- **Mind the meltdowns.** From stress 80, meltdowns feed on each other.
  Calm it down before it spirals.
- **Be nice to the character.** Curses make them dislike you, and a
  disliked player's vote only counts half.
