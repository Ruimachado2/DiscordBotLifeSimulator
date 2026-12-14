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
13. [Traits and items](#13-traits-and-items)
14. [The shop and activities](#14-the-shop-and-activities)
15. [Forms: werewolves, vampires, frogs and zombies](#15-forms-werewolves-vampires-frogs-and-zombies)
16. [Which events turn up](#16-which-events-turn-up)
17. [Omens, seasons and crazy days](#17-omens-seasons-and-crazy-days)
18. [Community tokens: vetoes and lucky rerolls](#18-community-tokens-vetoes-and-lucky-rerolls)
19. [Death, epitaphs and the next life](#19-death-epitaphs-and-the-next-life)
20. [Achievements and score](#20-achievements-and-score)
21. [Commands](#21-commands)
22. [Quick tips](#22-quick-tips)

---

## 1. Getting started

An admin runs `/start` in the channel to begin. From then on the bot
posts polls by itself. Your character starts as:

| | |
|---|---|
| Age | 16 (a teen) |
| Happiness, fitness, intelligence, social | 50 |
| Health | 100 |
| Stress | 20 |
| Money | 50, no job, living with their parents |
| Personality | rolled at random (see [Personality](#10-personality)) |

Use `/status` at any time to see how they're doing.

---

## 2. A day, step by step

1. **The poll opens.** The bot draws an event (a job interview, a
   suspicious toaster, a vampire at the door...) and posts it with its
   options as buttons. Each button shows the chance it works.
2. **Everyone votes.** Press a button. You can change your vote until
   the poll closes.
3. **The poll closes** at the next change-over time. The option with
   the most votes wins (a tie is settled at random).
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

## 3. Voting

How you vote matters, not just what you vote for.

| Situation | Effect on the roll |
|---|---|
| **Everyone agrees** (3+ voters, all for the same option) | +1 |
| **The community is torn** (the runner-up got at least 80% of the winner's votes, or a tie) | −1 |
| **Turnout streak**: 3 days or more in a row with at least 3 voters | +1 |

The turnout streak also earns [community tokens](#18-community-tokens-vetoes-and-lucky-rerolls).

### Special options

- **🎲 Let fate decide**: turns up on about a quarter of polls. If it
  wins, one of the other options is picked at random, and fate adds
  **+2** to its roll.
- **Veto this event** (red): only there when the community has a
  token. See [tokens](#18-community-tokens-vetoes-and-lucky-rerolls).
- **🍀 Lucky token**: a separate button, also only there with a token.

### No-vote nights

Some events take the choice away from you. On a werewolf's full moon,
for example, there are no buttons: an option is picked at random.

---

## 4. The dice and the odds

Every decision rolls a **D20** (a number from 1 to 20). Bonuses and
penalties (the "modifier") are added, and the total decides the result:

| Roll + modifier | Result |
|---|---|
| A natural **1** (whatever the modifier) | 💀 **Extreme failure** |
| 2 to 5 | High failure |
| 6 to 9 | Mild failure |
| 10 to 14 | Mild success |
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
| Fitness 70+, on options that check health | +1 |
| Fitness 25 or less, on options that check health | −1 |

**Momentum.**

- 🔥 **On a roll**: after 4 high (or extreme) successes in a row, +1 to
  every roll until the streak breaks.
- 🌧️ **In a slump**: after 2 failures in a row, −1 to every roll until
  something works.
- A mild success ends either streak.

**Everything else**: personality, traits and items, the character's
form, how well they get on with their partner, the day's omen, the
community's vote and fate's blessing.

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
high and extreme failures. A few have wild extras on a natural 20 or 1:
the lottery jackpot, the day everything goes wrong at once.

Difficulty multiplies what's at stake: a hard option pays 1.5× more
on success, and loses 1.5× more on a plain failure.

Results can also change the character's life: get a job or lose one,
move house, start dating, break up, have a child, adopt a pet, gain a
trait, turn into a vampire, and so on. Some of these only happen on a
success, and some only on a failure.

### Deadly options

Options marked ☠️ can kill. They only do it on an **extreme failure**
(a natural 1, a 5% chance), but then the life is over.

### Follow-ups

Some results start a story: the bot remembers and brings a follow-up
event a few days later (the exam after the course, the date after the
phone number). A follow-up that is due always comes before any other
event. If it can't happen yet (wrong age, say), it waits up to a week
and is then forgotten.

---

## 6. The stats

| Stat | Range | What it's for |
|---|---|---|
| 😊 Happiness | 0–100 | Mood. High is a bonus to rolls, very low is a penalty and harms health; long low spells lead to depression |
| ❤️ Health | 0–100 | At 0 the character dies. Recovers a little each night |
| 💪 Fitness | 0–100 | Bonus on physical rolls and faster healing when high; fades without training |
| 🧠 Intelligence | 0–100 | Clever choices, and better wages |
| 👥 Social | 0–100 | Friends soften bad days; low social means loneliness |
| 💰 Money | no limit | Pays for things; can go negative (debt) |
| 😰 Stress | 0–100 | Lower is better. 80+ hurts rolls and health, and can kill |

Effects on cards come in sizes. For most stats: XS 3, S 5, M 7, L 10,
XL 15, XXL 25. For money: XS 5, S 10, M 15, L 25, XL 50, XXL 100, and
from age 25 money amounts are 1.5× bigger.

---

## 7. Everyday life: what happens every night

After the day's decision, these happen in order and are listed in the
results post:

**Work and home**

- Wages, if they have a job, plus or minus the intelligence and
  personality bonuses (see [Money](#8-money-work-home-and-debt))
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

**Items** with running costs or daily joys (see [Traits and items](#13-traits-and-items)).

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

**Stats settle back.** Happiness, social, intelligence and fitness drift
towards 50, and stress towards 30. The pull is gentle when a stat is
close to normal (so good choices last) and stronger when it's far away
(so nothing stays extreme for ever). Personality and depression move
where "normal" is. Fitness above normal also loses an extra point every
third day: you have to keep training.

**Depression** builds or eases (see [Depression](#12-depression)), and the
**personality** grows a little (see [Personality](#10-personality)).

---

## 8. Money, work, home and debt

### Work

Jobs come from events and from the "Look for a job" activity. A job pays
a daily wage, and events can bring raises, promotions or the sack.

- **Intelligence**: from 15 points away from 50, wages go up (or down)
  by 1% per point. Intelligence 80 earns 30% more; 20 earns 30% less.
- **Personality**: driven people earn up to 20% more, laid-back people
  up to 20% less.
- Every job adds +1 stress a day.

### Home

| Living | Rent and bills a day |
|---|---|
| With parents | 0 |
| Shared flat | 5 |
| Own place | 9 |

Events move the character out (and sometimes back in).

### Savings

Money over 100 slowly goes on treats: 2% of the amount over 100 each
day. Big spenders spend more and enjoy it (+happiness); thrifty
characters spend less.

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
- **Debt advice**: when money is −60 or lower, a debt advice event can
  turn up.
- **Moving home**: an eviction can send them back to their parents.
- And of course: a job.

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

**Getting older**

- From 50, the most health the character can have drops by 1.5 a year
  (never below 30). At 70 the top is 70.
- From 75 there's a chance each year of dying peacefully of old age:
  9% at 75, 18% at 76, 27% at 77... up to 95%. It's spread over the
  year's days.

---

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
| 🎢 | Cautious | Daring | ±1 per point on **hard** options, ∓1 on **easy** ones. More supernatural and spider events |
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

---

## 11. Love, family and pets

### Partners

The character is single, dating or married. Events start, deepen and
end relationships. Dating costs 1 money a day and gives +1 happiness;
married life gives +1 happiness.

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
- **Juggling**: every partner beyond the first is **−3** on romance
  rolls (relationship, dating and affair events) and on any option that
  would add another partner. This ignores the ±5 cap, so a big harem
  really does need a natural 20.

### Children

Each child costs 1 money a day and adds stress (at most +2 a day), but
gives +1 happiness. When the character turns 55 the kids have grown up
and just visit (+1 happiness a day).

### Pets

Each pet costs 1 money a day; having any pets is −1 stress a day.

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

Debt is the usual cause, so depression never makes debt harder to pay
off: wages and parents' help aren't affected.

---

## 13. Traits and items

Traits are lasting bonuses, shown in `/status`. Most add to rolls that
check a stat; some cost money or bring joy every day; some make certain
kinds of event more likely.

| Trait | How you get it | What it does |
|---|---|---|
| Spider powers | A mutant spider bite | +2 on health rolls |
| Alien implant | The aliens | +2 on intelligence rolls |
| Online cult following | Internet fame | +1 on social rolls |
| Best friend | Friend events | +1 on social and stress rolls |
| Crumbles the pet toaster | Adopting the sentient toaster | +1 on intelligence rolls; toaster events twice as likely |
| Crumbles' grudge | Offending the sentient toaster | −1 on rolls that check stress; the toaster plots against you, its events twice as likely |
| Depression | See [Depression](#12-depression) | |
| Gym regular | Going to the gym | Fitness events much likelier, sport a bit likelier |
| Course certificate | Passing a course | +1 on intelligence rolls |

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

| Item | Bonus | Every day | More of these events |
|---|---|---|---|
| Second-hand car | +1 social rolls | −2 money | travel, dating |
| Garden hot tub | | −1 money, −1 stress | neighbours |
| Gaming PC | +1 intelligence rolls | −1 social | internet fame |
| Gym membership | +1 health rolls | −1 money | sport |
| Season ticket | | −1 money, +1 happiness | sport |
| Fancy kitchen | +1 happiness rolls | | food disasters, family chaos |

### The sentient toaster

One invention event can create Crumbles, a toaster with opinions. Adopt
it successfully and it becomes a helpful pet with its own events; fail
and it holds a grudge and sabotages you. Some grudge events give you a
chance to make peace.

---

## 14. The shop and activities

These are votes **any player can start**, without waiting for an event.
They run for an hour alongside the day's poll and **don't use up a
day**.

- `/shop`: vote on one thing to buy (see [Shop items](#shop-items)), or
  "Buy nothing".
- `/activity`: vote on what to do: the gym (pay for a session, train
  with your membership, go for a run), look for a job (or ask for a
  raise, or hunt for a better one), a course (evening classes or the
  library), or a night out (a big one, or quiet drinks).

Rules:

- A choice only happens if **more than half** of the votes pick it.
  Otherwise nothing happens.
- It rolls the dice like any other option, with the same modifiers
  and voting bonuses.
- Only one shop vote and one activity vote can be open at a time.
- Each can be used once a day by default; an admin can set 0–3 with
  `/shoplimit` and `/activitylimit`.
- Activities lead on to other things: training regularly makes you a
  gym regular (fitness events), a course leads to an exam a few days
  later.

---

## 15. Forms: werewolves, vampires, frogs and zombies

Everyone starts human, but some events change that. Each form has its
own events, and can usually be undone by the right event.

| Form | Every day | Bonuses | Special |
|---|---|---|---|
| 🧑 Human | | | Perfectly ordinary |
| 🐺 Werewolf | +1 stress | +2 on health rolls | On full moon nights nobody votes: the wolf decides |
| 🧛 Vampire | −1 happiness | +2 on social rolls | Never ages or dies of old age; heals slowly (1 a day); vampire hunters get closer the longer it lasts |
| 🐸 Frog | −1 social, −1 stress | | Lives in a pond: no wages, rent or spending, and only frog events happen. Needs a kiss |
| 🧟 Zombie | −1 health, −1 intelligence, −3 stress | +1 on health rolls | Never heals by itself; slowly falls apart |

Being two different creatures in one life earns **Shapeshifter**.

---

## 16. Which events turn up

There are hundreds of event cards in about 35 categories: school,
college, work, weird jobs, money madness, relationships, dating
disasters, affairs, family chaos, friends, neighbours, home life, pets
and animals, food disasters, travel mishaps, sports, internet fame,
celebrity encounters, bureaucracy, crisis, inventions, the supernatural,
aliens, time travel, mutant spiders, the sentient toaster, the frog,
werewolves, vampires, zombies, fitness, depression and seasonal events.

Each day the bot picks one at random from the events that **can**
happen:

- **Age**: many events only happen at certain stages of life.
- **Situation**: some need a job, a partner, a child, money, a certain
  home or a past event (you can't get divorced if you're single).
- **Form**: creature events only happen to that creature.
- **Season**: a few events only happen at a certain time of year.
- **Once-only** events never come back.
- An option is only offered if the character can take it (enough money,
  the right situation). Every event keeps at least two free options.
- The **last 5 events** aren't repeated unless there's nothing else.
- A **follow-up** that is due always comes first.

What makes an event **more likely**: its own weight, the character's
personality, traits and items, and the season.

---

## 17. Omens, seasons and crazy days

### Omens

Some days have an omen: a bonus or penalty on that day's roll. About
1 day in 5 gets a random one (a black cat −1, a four-leaf clover +2,
lucky socks +1, a broken mirror −2...). Rare **wild** omens (⚡) are
huge and ignore the ±5 cap: a cursed doll −5, every mirror in town
breaking −4, the pigeons bowing +4, a shooting star +5.

Special dates always have their own omen:

| Date | Omen |
|---|---|
| 1 January | New Year's Day, +3 |
| Friday the 13th | −2 |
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

## 18. Community tokens: vetoes and lucky rerolls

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

---

## 19. Death, epitaphs and the next life

The character can die from:

- a ☠️ deadly option on a natural 1
- health reaching 0 during an event
- health reaching 0 overnight: "worn out by stress" (stress 80+), or
  their health simply giving out
- old age, from 75 (vampires never die of old age)
- a zombie falling apart

When they die:

1. The bot posts how the life ended, with its score, achievements and
   **voter awards**: the most influential voter (backed the winner most
   often), the most dedicated, the agent of chaos (voted for deadly
   options), the lucky charm (behind natural 20s), the jinx (behind
   natural 1s) and fate's favourite.
2. Everyone votes on the **epitaph**: a few choices, some written for
   this particular life. It's settled at the next poll time.
3. The life goes into the **hall of past lives** (`/hall`).
4. An admin runs `/start` for a new life, which **inherits**:
   - an [heirloom](#heirlooms), picked by the last character's best stat
   - a quarter of their money (up to 250), on top of the usual 50

Each new life gets a fresh random personality.

---

## 20. Achievements and score

### Score

A life's score is:

- **1 point** per day lived
- **25 points** per achievement
- **1 point** per 20 money left at the end

### Achievements

| Achievement | How |
|---|---|
| Born Lucky | Roll three natural 20s in five days |
| Walking Disaster | Roll three natural 1s in five days |
| Money Bags | Have 2000 money |
| Rock Bottom | Sink to 50 money in debt |
| Zen Master | Get stress down to 4 or less |
| Social Butterfly | Reach 90 social |
| Peak Fitness | Reach 90 fitness |
| Big Brain | Reach 90 intelligence |
| Living the Dream | Reach 90 happiness |
| Nine Lives | End a day alive with 5 health or less |
| Own Front Door | Get a place of your own |
| Corner Office | Earn 25 a day |
| With Great Power | Gain spider powers before turning 25 |
| Frequent Flyer | Meet the aliens three times before turning 25 |
| Hopeless Romantic | Go on three disastrous dates |
| Seen It All | Live through events from 26 different categories |
| Through the Fog | Come out the other side of a depression |
| Hive Mind | Five unanimous decisions in a row (3+ voters) |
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
| Shapeshifter | Be two different creatures in one life |
| Living Legend | Reach the age of 80 |
| Gone Too Soon | Die before turning 25 |

---

## 21. Commands

**For everyone**

| Command | What it does |
|---|---|
| `/status` | The character's stats, age, home, job, family, personality, traits and streaks |
| `/story` | The character's recent events |
| `/recap` | How the life has gone since the last weekly recap |
| `/voters` | The voter leaderboard for this life |
| `/hall` | The hall of past lives: the best scores so far |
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
| `/pace` | 1, 2 or 3 polls a day |
| `/shoplimit` | How many shop votes a day (0–3) |
| `/activitylimit` | How many activity votes a day (0–3) |
| `/nextday` | Close the current poll now |
| `/reset` | Wipe the whole shared life |

---

## 22. Quick tips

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
