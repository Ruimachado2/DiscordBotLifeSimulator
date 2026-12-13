# Life 1 of 1 (seed 1)

- **Seed:** 1
- **Policy:** careful
- **Ageing:** Teen 14 days/year, Young adult 10 days/year, Adult 7 days/year, Senior 5 days/year
- **Replay:** `python playtest.py --new --seed 1 --auto 3000 --policy careful --date 2026-12-13`
- **Code:** `c6c8067` plus uncommitted changes

**Starting character:** age 16 · Happiness 50 · Health 100 · Fitness 50 · Intelligence 50 · Social 50 · Stress 20 · Money 50 · Living with parents, income 0/day, rent 0/day

**Personality:** Cheerful, Very easily bored, Couch potato, Driven

---

## Day 1 · Age 16 · The Parking Ticket Incident
`admin_parking_ticket_incident` · bureaucracy · Living with parents, income 0/day, rent 0/day

- **A. Pay the fine and apologise (65%, roll +2, costs 25)  ← chosen**
- B. Take it to the United Councils (45%, roll -2)
- C. Declare your car independent (60%, roll +1)
- D. Hide in the bakery (65%, roll +2)
- E. 🎲 Let fate decide

🎲 **13 +2 = 15** → **High success** (Stress +2)

> You pay the fine. The Duchy accepts your apology and the crisis is averted. You receive a medal for 'services to international calm' and a free croissant.

**Effects:** Money -25, Stress -10, Happiness +5  
**Daily life:** Everyday life Stress +1  
**Now:** Happiness 55 (+5) · Health 100 · Fitness 50 · Intelligence 50 · Social 50 · Stress 11 (-9) · Money 25 (-25)

## Day 2 · Age 16 · The Volcano Wing Challenge
`food_chilli_contest` · food_disasters · Living with parents, income 0/day, rent 0/day

- A. Eat all twelve wings (50%, roll -1, hard, ☠️ deadly)
- **B. Smuggle in a pint of milk (45%, roll -2)  ← chosen**
- C. Bribe the chef (55%, roll +0, costs 10)
- D. Become the commentator (60%, roll +1)

🎲 **19 -2 = 17** → **High success** (Very easily bored -2)

> You sip discreetly between wings and finish a respectable second place. Nobody suspects a thing.

**Effects:** Social +7, Happiness +7  
**Daily life:** Everyday life Stress +1  
**Now:** Happiness 62 (+7) · Health 100 · Fitness 50 · Intelligence 50 · Social 57 (+7) · Stress 12 (+1) · Money 25

🏃 **Activities: Sign up for an evening course** · 🎲 18 -2 = 16 → High success  
> You sign up, buy a very serious notebook and love the first class. The exam is in a few days.

**Effects:** Money -15, Stress +5, Intelligence +7 · follow-up `course_exam` on day 7

## Day 3 · Age 16 · Behind the Wheel
`behind_the_wheel` · adolescence · Living with parents, income 0/day, rent 0/day

- A. Let a parent teach you (60%, roll +1)
- **B. Teach yourself in a car park (50%, roll -1)  ← chosen**
- C. Don't bother (70%, roll +3, easy)
- ~~Pay for proper lessons~~ (locked: money 10 < 15)

🎲 **7 -1 = 6** → **Mild failure** (Intelligence, Health +2, Very easily bored -2, Couch potato -1)

> You master first gear and nothing else. You do a lot of very slow laps before the security guard sends you home.

**Effects:** Happiness -2, Intelligence -1, Stress +1 · sets personality = {"cheerful": 1, "curious": -2, "active": -1, "driven": 1, "daring": -1} · flags shaped_by_behind_the_wheel  
**Now:** Happiness 60 (-2) · Health 100 · Fitness 50 · Intelligence 56 (-1) · Social 57 · Stress 18 (+1) · Money 10

🌱 *Personality: Balanced → Cautious*

## Day 4 · Age 16 · The Pigeon-Racing Scandal
`sport_pigeon_scandal` · sports_and_competitions · Living with parents, income 0/day, rent 0/day

- A. Interrogate Sir Flapsworth (50%, roll -1)
- B. Go undercover as a pigeon (60%, roll +1)
- C. Ride the bus yourself (45%, roll -2)
- **D. Accept the bribe (50%, roll -1)  ← chosen**
- E. 🎲 Let fate decide

🎲 **18 -1 = 17** → **High success** (Money, Social -1)

> The treats are actually a bag of gold coins. You declare Sir Flapsworth innocent and retire to a nice flat with no pigeons.

**Effects:** Money +10, Stress -5  
**Daily life:** Everyday life Stress +1  
**Now:** Happiness 60 · Health 100 · Fitness 50 · Intelligence 56 · Social 57 · Stress 14 (-4) · Money 20 (+10)

## Day 5 · Age 16 · The Parrot Will See You Now
`job_parrot_interview` · weird_jobs · Living with parents, income 0/day, rent 0/day

🐦 *Omen: A bird pooed on your head (+1 to every roll)*

- **A. Answer every question seriously (55%, roll +0)  ← chosen**
- B. Squawk back at him (70%, roll +3)
- C. Bribe him with a cracker (55%, roll +0)
- D. Ask who's interviewing who (50%, roll -1)
- E. 🎲 Let fate decide

🎲 **14 +0 = 14** → **Mild success** (Intelligence, Stress +1, Very easily bored -2, 🐦 A bird pooed on your head +1)

> Mr Pickles squawks 'HIRED', then 'MAYBE', then 'CRACKER'. HR decides you're hired on probation, which is still a job.

**Effects:** Money +5, Intelligence +2, Happiness +2  
**Now:** Happiness 62 (+2) · Health 100 · Fitness 50 · Intelligence 58 (+2) · Social 57 · Stress 14 · Money 25 (+5)

## Day 6 · Age 16 · The Great Reunion Cook-Off
`family_reunion_cookoff` · family_chaos · Living with parents, income 0/day, rent 0/day

🍀 *Omen: A four-leaf clover (+2 to every roll)*

- A. Cook your signature dish (60%, roll +1)
- B. Sabotage the competition (55%, roll +0)
- **C. Volunteer as judge (70%, roll +3)  ← chosen**
- D. Order a takeaway (70%, roll +3, costs 10)

🎲 **4 +3 = 7** → **Mild failure** (Health, Social +2, Couch potato -1, 🍀 A four-leaf clover +2)

> You give first place to Uncle Derek's potato salad. Aunt Gwendolyn calls it 'a fix' and sits pointedly on the far side of the garden all afternoon.

**Effects:** Social -5, Happiness -3, Health -1  
**Daily life:** Rest and recovery Health +1  
**Now:** Happiness 59 (-3) · Health 100 · Fitness 50 · Intelligence 58 · Social 52 (-5) · Stress 14 · Money 25

## Day 7 · Age 16 · Exam Night
`course_exam` · college · follow-up · Living with parents, income 0/day, rent 0/day

- A. Revise all afternoon (50%, roll -1)
- **B. Wing it (65%, roll +2)  ← chosen**

🎲 **17 +2 = 19** → **High success** (Happiness +1, Cheerful +1)

> You bluff your way through with confidence and a bit of luck. You pass! The certificate is yours.

**Effects:** Happiness +5, Intelligence +5 · flags course_certificate  
**Daily life:** Everyday life Intelligence -1  
**Now:** Happiness 64 (+5) · Health 100 · Fitness 50 · Intelligence 62 (+4) · Social 52 · Stress 14 · Money 25

## Day 8 · Age 16 · The Rescue Centre
`pet_rescue_centre` · pets_and_animals · Living with parents, income 0/day, rent 0/day

- A. Adopt the wobbly dog (65%, roll +2, costs 10)
- B. Win over the hostile cat (40%, roll -3, hard, costs 10)
- C. Adopt the tortoise (85%, roll +6, easy, costs 5)
- **D. Just volunteer (60%, roll +1)  ← chosen**

🎲 **17 +1 = 18** → **High success** (Health, Social +2, Couch potato -1)

> You walk a dozen dogs every Saturday and make lots of friends, some of them human.

**Effects:** Social +7, Happiness +5  
**Daily life:** Everyday life Happiness -1, Intelligence -1  
**Now:** Happiness 68 (+4) · Health 100 · Fitness 50 · Intelligence 61 (-1) · Social 59 (+7) · Stress 14 · Money 25

## Day 9 · Age 16 · Snowed In (Literally)
`season_festive_snow_globe` · seasonal · Living with parents, income 0/day, rent 0/day

🐦 *Omen: A bird pooed on your head (+1 to every roll)*

- A. Shake your way out (70%, roll +3)
- B. Befriend the tiny snowman (65%, roll +2)
- C. Wave for help (70%, roll +3)
- **D. Enjoy the snow globe life (75%, roll +4)  ← chosen**

🎲 **14 +4 = 18** → **High success** (Stress, Happiness +2, Cheerful +1, 🐦 A bird pooed on your head +1)

> You make snow angels, have a snowball fight with the snowman and pop out the next morning refreshed and glowing.

**Effects:** Stress -10, Happiness +5  
**Daily life:** Everyday life Happiness -1, Intelligence -1, Stress +2  
**Now:** Happiness 72 (+4) · Health 100 · Fitness 50 · Intelligence 60 (-1) · Social 59 · Stress 6 (-8) · Money 25

## Day 10 · Age 16 · The Pigeon-Racing Scandal
`sport_pigeon_scandal` · sports_and_competitions · Living with parents, income 0/day, rent 0/day

- A. Interrogate Sir Flapsworth (60%, roll +1)
- B. Go undercover as a pigeon (60%, roll +1)
- **C. Ride the bus yourself (55%, roll +0)  ← chosen**
- D. Accept the bribe (55%, roll +0)

🎲 **3 +0 = 3** → **High failure** (Intelligence +1, Course certificate +1, Very easily bored -2)

> You fall asleep and wake up at the end of the line in a town where pigeons are the government. They have heard about you.

**Effects:** Intelligence -5, Stress +5  
**Daily life:** Everyday life Happiness -1, Stress +1  
**Now:** Happiness 71 (-1) · Health 100 · Fitness 50 · Intelligence 55 (-5) · Social 59 · Stress 12 (+6) · Money 25

## Day 11 · Age 16 · A Lifetime Supply of Spoons
`money_lifetime_supply` · money_madness · Living with parents, income 0/day, rent 0/day

- A. Sell them online (50%, roll -1)
- B. Build a spoon fortress (55%, roll +0)
- C. Become a spoon musician (65%, roll +2)
- **D. Demand they take them back (65%, roll +2)  ← chosen**

🎲 **12 +2 = 14** → **Mild success** (Social, Stress +2)

> They take back 79,000 spoons and leave 1,000 'as a goodwill gesture'. You now have a spoon for every occasion and several for none.

**Effects:** Money +2, Stress -3  
**Daily life:** Everyday life Happiness -1, Stress +1  
**Now:** Happiness 70 (-1) · Health 100 · Fitness 50 · Intelligence 55 · Social 59 · Stress 10 (-2) · Money 27 (+2)

🛒 **The shop: Build a gaming PC** · 🎲 10 -1 = 9 → Mild failure  
> The PC is yours, but the lights are stuck on rainbow mode. Your bedroom looks like a nightclub for one.

**Effects:** Money -25, Happiness -2 · flags item_gaming_pc

## Day 12 · Age 16 · Your First Summer Job
`summer_job` · work · Living with parents, income 0/day, rent 0/day

- A. Work at a restaurant (60%, roll +1)
- **B. Work at a supermarket (85%, roll +6, easy)  ← chosen**
- ~~Start a small business~~ (locked: money 2 < 20)
- ~~Enjoy your summer~~ (locked: costs 5, only 2 money)

🎲 **6 +6 = 12** → **Mild success** (Health +3, Couch potato -1, Cautious +1, Easy option +3)

> You save a little, but spend most of it on the reduced doughnuts at the end of every shift.

**Effects:** Stress +3, Money +3  
**Daily life:** Gaming PC Social -1; Everyday life Stress +1  
**Now:** Happiness 68 · Health 100 · Fitness 50 · Intelligence 55 · Social 58 (-1) · Stress 14 (+4) · Money 5 (+3)

🏃 **Activities: Go for a run** · 🎲 18 +1 = 19 → High success  
> A lovely run. Your lungs burn, the park is beautiful and you get home feeling brand new.

**Effects:** Fitness +5, Happiness +5

## Day 13 · Age 16 · The Wrong Flight
`travel_wrong_flight` · travel_mishaps · Living with parents, income 0/day, rent 0/day

🧦 *Omen: Lucky socks day (+1 to every roll)*

- A. Pretend you meant to come (65%, roll +2)
- B. Learn Flumpanian on the spot (60%, roll +1)
- **C. Run for Grand Duke (70%, roll +3)  ← chosen**
- D. 🎲 Let fate decide
- ~~Demand a flight home~~ (locked: costs 25, only 5 money)

🎲 **8 +3 = 11** → **Mild success** (Social, Happiness +1, Cheerful +1, 🧦 Lucky socks day +1)

> You win, but only after a recount. The swan becomes your deputy and hisses at you through every meeting.

**Effects:** Stress +5, Happiness +5, Social +3, Money +2  
**Daily life:** Gaming PC Social -1; Everyday life Happiness -2  
**Now:** Happiness 76 (+3) · Health 100 · Fitness 55 · Intelligence 55 · Social 60 (+2) · Stress 19 (+5) · Money 7 (+2)

## Day 14 · Age 16 · The Starter Has Started
`food_sentient_sourdough` · food_disasters · Living with parents, income 0/day, rent 0/day

- A. Bake it immediately (60%, roll +1)
- B. Adopt it as family (70%, roll +3)
- **C. Enter it in a talent show (60%, roll +1)  ← chosen**
- D. Flee the kitchen (65%, roll +2)

🎲 **18 +1 = 19** → **High success** (Social +1)

> The starter sings a moving ballad about yeast. The judges weep. You take home first prize and a lifetime supply of butter.

**Effects:** Money +10, Social +7  
**Daily life:** Gaming PC Social -1; Everyday life Happiness -2, Social -1  
**Now:** Happiness 74 (-2) · Health 100 · Fitness 55 · Intelligence 55 · Social 65 (+5) · Stress 19 · Money 17 (+10)

🎂 *Birthday! Now 17.*

## Day 15 · Age 17 · The Cursed Car Boot Bargain
`super_car_boot_curse` · supernatural · Living with parents, income 0/day, rent 0/day

🧂 *Omen: Somebody spilled the salt (-1 to every roll)*

- A. Sell it at the next car boot (50%, roll -1)
- **B. Hire an exorcist (50%, roll -1, costs 15)  ← chosen**
- C. Befriend the clown (60%, roll +1)
- D. Read the small print (50%, roll -1)

🎲 **17 -1 = 16** → **High success** (🧂 Somebody spilled the salt -1)

> The exorcist waves a feather duster, chants for an hour and the clown cracks clean in half. The hats stop appearing. You are free.

**Effects:** Money -15, Stress -10, Health +5  
**Daily life:** Gaming PC Social -1; Everyday life Happiness -1, Social -1, Stress +1, Fitness -1  
**Now:** Happiness 73 (-1) · Health 100 · Fitness 54 (-1) · Intelligence 55 · Social 63 (-2) · Stress 10 (-9) · Money 2 (-15)

## Day 16 · Age 17 · The Garage Invention
`invent_garage_disaster` · inventions · Living with parents, income 0/day, rent 0/day

- A. Switch it on full power (45%, roll -2, hard, ☠️ deadly)
- B. Test it on one small chore (55%, roll +0)
- **C. Sell it to a neighbour (50%, roll -1)  ← chosen**
- D. Run away from the garage (65%, roll +2)

🎲 **19 -1 = 18** → **High success** (Social, Money -1)

> Your neighbour Derek pays you a tidy sum. The machine works perfectly for him, and he brings you a homemade pie every week as a thank-you.

**Effects:** Money +10, Social +5  
**Daily life:** Gaming PC Social -1; Everyday life Happiness -1, Social -1, Stress +1  
**Now:** Happiness 72 (-1) · Health 100 · Fitness 54 · Intelligence 55 · Social 66 (+3) · Stress 11 (+1) · Money 12 (+10)

## Day 17 · Age 17 · The Worst Ghost in Britain
`ghost_bad_haunter` · supernatural · Living with parents, income 0/day, rent 0/day

- A. Give him haunting lessons (60%, roll +1)
- B. Pretend to be terrified (65%, roll +2)
- C. Charge tourists to see him (55%, roll +0)
- **D. Introduce him to a dating app (60%, roll +1)  ← chosen**
- E. 🎲 Let fate decide

🎲 **12 +1 = 13** → **Mild success** (Social +1)

> Gerald goes on a lovely date, then gets ghosted. By a ghost. He seems to think that's normal and is hopeful about Thursday.

**Effects:** Happiness +5, Stress -2  
**Daily life:** Gaming PC Social -1; Everyday life Happiness -2, Social -1, Stress +1  
**Now:** Happiness 75 (+3) · Health 100 · Fitness 54 · Intelligence 55 · Social 64 (-2) · Stress 10 (-1) · Money 12

## Day 18 · Age 17 · Great-Aunt Mildred's Trifle
`food_cursed_trifle` · food_disasters · Living with parents, income 0/day, rent 0/day

🪞 *Omen: A mirror broke this morning (-2 to every roll)*

- **A. Follow it exactly (55%, roll +0)  ← chosen**
- B. Skip the chanting (60%, roll +1)
- C. Improve the recipe (45%, roll -2)
- D. Buy one and lie (40%, roll -3, costs 5)

🎲 **8 +0 = 8** → **Mild failure** (Happiness, Intelligence +1, Course certificate +1, Gaming PC +1, Cheerful +1, Very easily bored -2, 🪞 A mirror broke this morning -2)

> The custard sets with a faint face in it that frowns at everyone. The trifle tastes lovely, but nobody can bring themselves to eat it.

**Effects:** Happiness -5, Social -3  
**Daily life:** Gaming PC Social -1; Everyday life Happiness -1, Stress +1, Fitness -1  
**Now:** Happiness 69 (-6) · Health 100 · Fitness 53 (-1) · Intelligence 55 · Social 60 (-4) · Stress 11 (+1) · Money 12

🏃 **Activities: Study at the library** · 🎲 18 +0 = 18 → High success  
> A long, quiet afternoon of reading. You leave with a head full of facts and a strong desire to share them.

**Effects:** Intelligence +5, Stress -3

## Day 19 · Age 17 · The Pigeon-Racing Scandal
`sport_pigeon_scandal` · sports_and_competitions · Living with parents, income 0/day, rent 0/day

🪐 *Omen: Mercury is in retrograde (-1 to every roll)*

- A. Interrogate Sir Flapsworth (60%, roll +1)
- B. Go undercover as a pigeon (55%, roll +0)
- **C. Ride the bus yourself (55%, roll +0)  ← chosen**
- D. Accept the bribe (45%, roll -2)

🎲 **2 +0 = 2** → **High failure** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, 🪐 Mercury is in retrograde -1)

> You fall asleep and wake up at the end of the line in a town where pigeons are the government. They have heard about you.

**Effects:** Intelligence -5, Stress +5  
**Daily life:** Gaming PC Social -1; Everyday life Happiness -1, Stress +1  
**Now:** Happiness 68 (-1) · Health 100 · Fitness 53 · Intelligence 55 (-5) · Social 59 (-1) · Stress 14 (+6) · Money 12

🌱 *🌧️ In a slump: 2 failures in a row. -1 to every roll until something works.*

🏃 **Activities: Study at the library** · 🎲 15 -1 = 14 → Mild success  
> You learn quite a lot, mostly about the man at the next table who reads with his lips moving.

**Effects:** Intelligence +2, Stress -1

## Day 20 · Age 17 · Behind the Wheel
`behind_the_wheel` · adolescence · Living with parents, income 0/day, rent 0/day

- A. Let a parent teach you (60%, roll +1)
- **B. Teach yourself in a car park (55%, roll +0)  ← chosen**
- C. Don't bother (75%, roll +4, easy)
- ~~Pay for proper lessons~~ (locked: money 12 < 15)

🎲 **8 +0 = 8** → **Mild failure** (Intelligence, Health +2, Course certificate +1, Gaming PC +1, Very easily bored -2, Couch potato -1, In a slump (2 in a row) -1)

> You master first gear and nothing else. You do a lot of very slow laps before the security guard sends you home.

**Effects:** Happiness -2, Intelligence -1, Stress +1  
**Daily life:** Gaming PC Social -1  
**Now:** Happiness 66 (-2) · Health 100 · Fitness 53 · Intelligence 56 (-1) · Social 58 (-1) · Stress 14 (+1) · Money 12

🏃 **Activities: Go for a run** · 🎲 3 +0 = 3 → High failure  
> It pours with rain the second you leave the house. You come home soaked, cold and somehow muddier than the dog.

**Effects:** Happiness -5

## Day 21 · Age 17 · The Great Reunion Cook-Off
`family_reunion_cookoff` · family_chaos · Living with parents, income 0/day, rent 0/day

- A. Cook your signature dish (55%, roll +0)
- B. Sabotage the competition (50%, roll -1)
- **C. Volunteer as judge (55%, roll +0)  ← chosen**
- D. Order a takeaway (50%, roll -1, costs 10)
- E. 🎲 Let fate decide

🎲 **17 +0 = 17** → **High success** (Health, Social +2, Couch potato -1, In a slump (3 in a row) -1)

> You eat 37 dishes, give everyone a diplomatic 'joint first place' and are hailed as the family's wisest member. Nobody remembers who won.

**Effects:** Social +10, Happiness +7, Health +3  
**Daily life:** Gaming PC Social -1; Everyday life Social -1, Fitness -1  
**Now:** Happiness 68 (+7) · Health 100 · Fitness 52 (-1) · Intelligence 56 · Social 66 (+8) · Stress 14 · Money 12

🌱 *The slump is over.*

## Day 22 · Age 17 · The Starter Has Started
`food_sentient_sourdough` · food_disasters · Living with parents, income 0/day, rent 0/day

- A. Bake it immediately (60%, roll +1)
- B. Adopt it as family (70%, roll +3)
- **C. Enter it in a talent show (60%, roll +1)  ← chosen**
- D. Flee the kitchen (65%, roll +2)

🎲 **16 +1 = 17** → **High success** (Social +1)

> The starter sings a moving ballad about yeast. The judges weep. You take home first prize and a lifetime supply of butter.

**Effects:** Money +10, Social +7  
**Daily life:** Gaming PC Social -1; Everyday life Social -2  
**Now:** Happiness 68 · Health 100 · Fitness 52 · Intelligence 56 · Social 70 (+4) · Stress 14 · Money 22 (+10)

🛒 **The shop: Season ticket for the local team** · 🎲 11 +1 = 12 → Mild success  
> Your seat has a perfect view of a pillar. You still sing every song, mostly at the pillar.

**Effects:** Money -15, Happiness +3 · flags item_season_ticket

## Day 23 · Age 17 · The Suspicious Inheritance
`family_suspicious_inheritance` · family_chaos · Living with parents, income 0/day, rent 0/day

- **A. Accept everything (70%, roll +3)  ← chosen**
- B. Ask for a death certificate (55%, roll +0)
- C. Play the cursed accordion (45%, roll -2, hard)
- D. Just make him a cup of tea (60%, roll +1)
- E. 🎲 Let fate decide

🎲 **9 +3 = 12** → **Mild success** (Happiness, Stress +2, Cheerful +1)

> The lighthouse is lovely, but the lamp only works if you sing to it. You do, every night. The passing ships seem to appreciate it.

**Effects:** Money +5, Happiness +3  
**Daily life:** Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -1, Social -1  
**Now:** Happiness 74 (+3) · Health 100 · Fitness 52 · Intelligence 56 · Social 68 (-2) · Stress 14 · Money 11 (+4)

🏃 **Activities: A big night out** · 🎲 14 +1 = 15 → High success  
> A brilliant night. You dance, you laugh, you sing badly and loudly, and you get home happy and very tired.

**Effects:** Money -10, Social +7, Happiness +5, Stress -5

## Day 24 · Age 17 · The Oddly Specific Fortune Teller
`super_specific_fortune` · supernatural · Living with parents, income 0/day, rent 0/day

🌠 *Omen: A shooting star granted a wish (+5 to every roll)*

- **A. Accept the sandwich (95%, roll +8)  ← chosen**
- B. Refuse the sandwich (95%, roll +8)
- C. Ask Zelda for more details (85%, roll +6)
- D. Become a fortune teller too (85%, roll +6)

🎲 **8 +8 = 16** → **High success** (Health, Happiness +3, Cheerful +1, Couch potato -1, ⚡ 🌠 A shooting star granted a wish +5)

> You take a bite. It's the best sandwich you've ever eaten. Clive turns out to own a sandwich empire and offers you a job as Chief Taster.

**Effects:** Happiness +7, Money +10  
**Daily life:** Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -3, Stress +1, Fitness -1  
**Now:** Happiness 83 (+4) · Health 100 · Fitness 51 (-1) · Intelligence 56 · Social 71 (-4) · Stress 10 (+1) · Money 10 (+9)

## Day 25 · Age 17 · Grandma Goes Pro
`family_extreme_grandparent` · family_chaos · Living with parents, income 0/day, rent 0/day

- A. Join her team (50%, roll -1, hard)
- B. Be her hype person (65%, roll +2)
- C. Stage an intervention (65%, roll +2)
- **D. Ask for a cut of her money (60%, roll +1)  ← chosen**

🎲 **18 +1 = 19** → **High success** (In high spirits +1)

> Nana is so moved by your audacity that she gives you a generous cut and a signed headset.

**Effects:** Money +10, Happiness +5  
**Daily life:** Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -2, Stress +1  
**Now:** Happiness 85 (+2) · Health 100 · Fitness 51 · Intelligence 56 · Social 68 (-3) · Stress 11 (+1) · Money 19 (+9)

## Day 26 · Age 17 · Snowed In (Literally)
`season_festive_snow_globe` · seasonal · Living with parents, income 0/day, rent 0/day

🐈‍⬛ *Omen: A black cat crossed the path (-1 to every roll)*

- A. Shake your way out (65%, roll +2)
- B. Befriend the tiny snowman (60%, roll +1)
- C. Wave for help (65%, roll +2)
- **D. Enjoy the snow globe life (70%, roll +3)  ← chosen**

🎲 **8 +3 = 11** → **Mild success** (Stress, Happiness +2, Cheerful +1, In high spirits +1, 🐈‍⬛ A black cat crossed the path -1)

> It's peaceful in there, though the snow gets everywhere. You leave relaxed, but you're finding glitter in your ears until January.

**Effects:** Stress -5, Happiness +2  
**Daily life:** Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -1, Stress +2  
**Now:** Happiness 84 (-1) · Health 100 · Fitness 51 · Intelligence 56 · Social 66 (-2) · Stress 8 (-3) · Money 18 (-1)

## Day 27 · Age 17 · Famous Overnight
`net_overnight_celebrity` · internet_fame · Living with parents, income 0/day, rent 0/day

- A. Go live and lean into it (65%, roll +2)
- B. Delete every app (75%, roll +4)
- **C. Sell merch immediately (60%, roll +1)  ← chosen**
- D. Post a humble explanation (70%, roll +3)

🎲 **5 +1 = 6** → **Mild failure** (Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> You sell four mugs. One is returned with a note: 'not the eyebrow I remember'.

**Effects:** Money -5, Stress +2  
**Daily life:** Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -1, Stress +1, Fitness -1  
**Now:** Happiness 81 (-3) · Health 100 · Fitness 50 (-1) · Intelligence 56 · Social 64 (-2) · Stress 11 (+3) · Money 12 (-6)

## Day 28 · Age 17 · Mutiny on the Golden Years
`travel_pensioner_cruise` · travel_mishaps · Living with parents, income 0/day, rent 0/day

- A. Join the mutiny (65%, roll +2)
- B. Lead a counter-mutiny (45%, roll -2, hard)
- **C. Negotiate peace (70%, roll +3)  ← chosen**
- D. Hide in the sauna (70%, roll +3)

🎲 **10 +3 = 13** → **Mild success** (Intelligence, Stress +2, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> Peace is reached, but only after you agree to a daily quiz. You lose every day, and the custard creams go to the winners.

**Effects:** Intelligence +3, Stress -3, Social +2  
**Daily life:** Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3, Social -1, Stress +1  
**Now:** Happiness 79 (-2) · Health 100 · Fitness 50 · Intelligence 59 (+3) · Social 64 · Stress 9 (-2) · Money 11 (-1)

🎂 *Birthday! Now 18. A new stage of life: Young adult.*

🏃 **Activities: Study at the library** · 🎲 18 +1 = 19 → High success  
> A long, quiet afternoon of reading. You leave with a head full of facts and a strong desire to share them.

**Effects:** Intelligence +5, Stress -3

## Day 29 · Age 18 · Professional Mattress Tester
`job_mattress_tester` · weird_jobs · Living with parents, income 0/day, rent 0/day

- **A. Sleep with total commitment (65%, roll +2)  ← chosen**
- B. Write brutally honest reviews (60%, roll +1)
- C. Bounce on every bed (70%, roll +3)
- D. Unionise the display beds (60%, roll +1)

🎲 **19 +2 = 21** → **High success** (Health, Stress +3, Couch potato -1)

> You sleep so beautifully that a crowd gathers. Someone films it. 'Peaceful Window Sleeper' gets two million views and Nigel promotes you to Head of Naps.

**Effects:** Money +10, Happiness +7, Stress -7 · sets personality = {"cheerful": 1, "curious": -2, "active": -2, "driven": 1, "daring": -1} · flags shaped_by_job_mattress_tester  
**Daily life:** Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Intelligence -1, Stress +2  
**Now:** Happiness 83 (+4) · Health 100 · Fitness 50 · Intelligence 63 (-1) · Social 63 (-1) · Stress 2 (-4) · Money 20 (+9)

🌱 *Personality: Couch potato → Very couch potato*

🏆 **Zen Master**: Get stress down to 4 or less

## Day 30 · Age 18 · Grandma Goes Pro
`family_extreme_grandparent` · family_chaos · Living with parents, income 0/day, rent 0/day

- **A. Join her team (50%, roll -1, hard)  ← chosen**
- B. Be her hype person (60%, roll +1)
- C. Stage an intervention (65%, roll +2)
- D. Ask for a cut of her money (60%, roll +1)

🎲 **13 -1 = 12** → **Mild success** (Intelligence, Stress +2, Course certificate +1, Gaming PC +1, Very easily bored -2, Cautious -1, In high spirits +1, Hard option -3)

> You win, mostly because you died early and stayed out of Nana's way. She hugs you on stage, then quietly mutes your microphone for the trophy speech.

**Effects:** Stress +5, Happiness +7, Social +5, Money +3  
**Daily life:** Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -1, Intelligence -1, Stress +1  
**Now:** Happiness 86 (+3) · Health 100 · Fitness 50 · Intelligence 62 (-1) · Social 66 (+3) · Stress 8 (+6) · Money 22 (+2)

## Day 31 · Age 18 · The Eviction of Love
`home_parents_patience` · home_life · Living with parents, income 0/day, rent 0/day

🌈 *Omen: A double rainbow (+1 to every roll)*

- A. Finally move out (65%, roll +2, costs 15)
- B. Out-sing the mariachi band (60%, roll +1, hard)
- **C. Pretend you've already left (75%, roll +4)  ← chosen**
- ~~Start paying them rent~~ (locked: costs 25, only 22 money)

🎲 **13 +4 = 17** → **High success** (Stress, Intelligence +2, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1, 🌈 A double rainbow +1)

> Nobody suspects a thing. You live like a ghost, eating leftovers at 3 a.m.

**Effects:** Stress -5, Money +5  
**Daily life:** Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -1, Intelligence -1, Stress +2  
**Now:** Happiness 83 (-3) · Health 100 · Fitness 50 · Intelligence 61 (-1) · Social 64 (-2) · Stress 5 (-3) · Money 26 (+4)

## Day 32 · Age 18 · Your Future Is Now (Your Job)
`job_fortune_cookie_writer` · weird_jobs · Living with parents, income 0/day, rent 0/day

- A. Write genuinely wise fortunes (65%, roll +2)
- B. Make the fortunes oddly specific (75%, roll +4)
- **C. Copy-paste 'Help, I'm trapped' (75%, roll +4)  ← chosen**
- D. Hide a treasure map in them (65%, roll +2)

🎲 **1 +4 = 5** → **Extreme failure** (Stress +3, In high spirits +1)

> An international rescue team abseils through the factory skylight, live on the news. Your neighbours see it. You have to send the rescuers a fruit basket.

**Effects:** Stress +7, Money -5  
**Daily life:** Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Intelligence -1  
**Now:** Happiness 80 (-3) · Health 100 · Fitness 50 · Intelligence 60 (-1) · Social 63 (-1) · Stress 12 (+7) · Money 20 (-6)

## Day 33 · Age 18 · The Get-Rich-Quick Scheme
`money_get_rich_scheme` · money_madness · Living with parents, income 0/day, rent 0/day

- A. Sell bottled 'mountain air' (65%, roll +2)
- **B. Rent out your shadow (65%, roll +2)  ← chosen**
- C. Train pigeons as couriers (50%, roll -1, hard)
- D. Write a book on getting rich (65%, roll +2)

🎲 **11 +2 = 13** → **Mild success** (Health +3, Very couch potato -2, In high spirits +1)

> The sun comes out for exactly one afternoon. You shade a single sunbather for an hour and earn enough for the bus home.

**Effects:** Money +5, Health +2, Stress -2  
**Daily life:** Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3, Stress +1  
**Now:** Happiness 78 (-2) · Health 100 · Fitness 50 · Intelligence 60 · Social 62 (-1) · Stress 11 (-1) · Money 24 (+4)

🏃 **Activities: Quiet drinks with friends** · 🎲 18 +1 = 19 → High success  
> A lovely, easy evening with your favourite people. You feel properly caught up.

**Effects:** Social +5, Stress -5

## Day 34 · Age 18 · The New Neighbour
`friend_new_neighbour` · friends · Living with parents, income 0/day, rent 0/day

- A. Bring round a welcome cake (60%, roll +1, costs 5)
- B. Ask about the canoe (60%, roll +1)
- C. Help them unpack (35%, roll -4, hard)
- **D. Keep yourself to yourself (90%, roll +7, easy)  ← chosen**
- E. 🎲 Let fate decide

🎲 **18 +7 = 25** → **High success** (Stress +3, Cautious +1, Easy option +3)

> You exchange friendly waves for years. It's a perfectly good arrangement.

**Effects:** Stress -3  
**Daily life:** Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -2, Social -1, Stress +2  
**Now:** Happiness 77 (-1) · Health 100 · Fitness 50 · Intelligence 60 · Social 65 (-2) · Stress 5 (-1) · Money 23 (-1)

🏃 **Activities: Pay for a gym session** · 🎲 6 +0 = 6 → Mild failure  
> You spend most of the session working out how the rowing machine turns on. It doesn't. You row in silence, on nothing.

**Effects:** Money -10, Happiness -2 · flags gym_regular

## Day 35 · Age 18 · The Parrot Will See You Now
`job_parrot_interview` · weird_jobs · Living with parents, income 0/day, rent 0/day

- A. Answer every question seriously (65%, roll +2)
- **B. Squawk back at him (65%, roll +2)  ← chosen**
- C. Bribe him with a cracker (45%, roll -2)
- D. Ask who's interviewing who (60%, roll +1)

🎲 **9 +2 = 11** → **Mild success** (Social, Happiness +1, Cheerful +1)

> Your squawk impresses Mr Pickles, who hires you on the spot, but only as a part-time translator, paid partly in seeds.

**Effects:** Money +5, Social +3, Happiness +3  
**Daily life:** Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -2, Social -1, Stress +1  
**Now:** Happiness 77 (+2) · Health 100 · Fitness 50 · Intelligence 60 · Social 66 (+1) · Stress 6 (+1) · Money 17 (+4)

## Day 36 · Age 18 · Flying the Nest
`home_moving_out` · home_life · Living with parents, income 0/day, rent 0/day

🪐 *Omen: Mercury is in retrograde (-1 to every roll)*

- A. Move in with flatmates (55%, roll +0, costs 15)
- **B. Move into the shed (85%, roll +6, easy)  ← chosen**
- C. Refuse to leave (40%, roll -3, hard)
- ~~Get a place of your own~~ (locked: costs 50, only 17 money)

🎲 **4 +6 = 10** → **Mild success** (Happiness +2, Cheerful +1, Cautious +1, 🪐 Mercury is in retrograde -1, Easy option +3)

> The shed is cosy, but the lawnmower lives there too and refuses to budge. You fall asleep next to it every night.

**Effects:** Social -5, Money +1, Happiness +1  
**Daily life:** Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -2, Stress +1  
**Now:** Happiness 77 · Health 100 · Fitness 50 · Intelligence 60 · Social 60 (-6) · Stress 7 (+1) · Money 17

## Day 37 · Age 18 · The Job Centre
`work_job_hunt` · work · Living with parents, income 0/day, rent 0/day

- A. Office job at Grey Box Ltd (60%, roll +1)
- B. Kitchen porter at Burger Baron (60%, roll +1)
- C. Professional queue stander (70%, roll +3)
- **D. The damp leaflet (35%, roll -4, hard)  ← chosen**

🎲 **5 -4 = 1** → **High failure** (Intelligence, Health +2, Course certificate +1, Gaming PC +1, Very easily bored -2, Very couch potato -2, Cautious -1, Hard option -3)

> Your first task is testing the anti-gravity boots. You spend a week on the ceiling, and the job goes to someone who can reach the floor.

**Effects:** Stress +5, Health -10  
**Daily life:** Gaming PC Social -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -2  
**Now:** Happiness 76 (-1) · Health 92 (-8) · Fitness 50 · Intelligence 60 · Social 59 (-1) · Stress 12 (+5) · Money 16 (-1)

## Day 38 · Age 18 · The Eviction of Love
`home_parents_patience` · home_life · Living with parents, income 0/day, rent 0/day

- A. Finally move out (50%, roll -1, costs 15)
- **B. Out-sing the mariachi band (45%, roll -2, hard)  ← chosen**
- C. Pretend you've already left (65%, roll +2)
- ~~Start paying them rent~~ (locked: costs 25, only 16 money)

🎲 **5 -2 = 3** → **High failure** (Happiness, Social +1, Cheerful +1, Cautious -1, Hard option -3)

> You lose the sing-off badly. The band writes a new song about it. It's a hit.

**Effects:** Happiness -7, Social -7 · sets living = shared  
**Daily life:** Rent and bills Money -5; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -1  
**Now:** Happiness 69 (-7) · Health 94 (+2) · Fitness 50 · Intelligence 60 · Social 51 (-8) · Stress 12 · Money 10 (-6)
**Life change:** Sharing a flat, income 0/day, rent 5/day

🎂 *Birthday! Now 19.*

🌱 *🌧️ In a slump: 2 failures in a row. -1 to every roll until something works.*

## Day 39 · Age 19 · Snowed In (Literally)
`season_festive_snow_globe` · seasonal · Sharing a flat, income 0/day, rent 5/day

- A. Shake your way out (55%, roll +0)
- B. Befriend the tiny snowman (50%, roll -1)
- C. Wave for help (55%, roll +0)
- **D. Enjoy the snow globe life (65%, roll +2)  ← chosen**
- E. 🎲 Let fate decide

🎲 **3 +2 = 5** → **High failure** (Stress, Happiness +2, Cheerful +1, In a slump (2 in a row) -1)

> You lose track of time. When you finally get out, you've missed two days and the Christmas party. Everyone assumed you'd emigrated.

**Effects:** Health -5, Happiness -5  
**Daily life:** Rent and bills Money -5; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2  
**Now:** Happiness 65 (-4) · Health 91 (-3) · Fitness 50 · Intelligence 60 · Social 50 (-1) · Stress 12 · Money 4 (-6)

🏃 **Activities: Look for a job** · 🎲 12 -1 = 11 → Mild success  
> You get a job, though the interviewer called you by the wrong name throughout. You've decided to answer to it.

**Effects:** Stress +5, Happiness +2 · sets income = 6

## Day 40 · Age 19 · Professional Mattress Tester
`job_mattress_tester` · weird_jobs · Sharing a flat, income 6/day, rent 5/day

- **A. Sleep with total commitment (50%, roll -1)  ← chosen**
- B. Write brutally honest reviews (55%, roll +0)
- C. Bounce on every bed (55%, roll +0)
- D. Unionise the display beds (50%, roll -1)

🎲 **15 -1 = 14** → **Mild success** (Health, Stress +2, Very couch potato -2, In a slump (3 in a row) -1)

> You sleep beautifully for four hours, then sleepwalk into the stockroom. The customers are charmed. Nigel is less charmed.

**Effects:** Money +5, Happiness +3, Stress -3  
**Daily life:** Wages Money +6; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -1  
**Now:** Happiness 70 (+3) · Health 93 (+2) · Fitness 50 · Intelligence 60 · Social 49 (-1) · Stress 15 (-2) · Money 10 (+6)

🌱 *The slump is over.*

🏃 **Activities: Hunt for a better job** · 🎲 1 -3 = -2 → Extreme failure  
> You leave your CV on the office printer. It's for a job at your boss's best friend's company. Everybody knows now. No new job.

**Effects:** Stress +7, Happiness -7

## Day 41 · Age 19 · A Strange Little Spider
`spider_bite` · mutant_spider · Sharing a flat, income 6/day, rent 5/day

🐈‍⬛ *Omen: A black cat crossed the path (-1 to every roll)*

- **A. Go to the hospital (40%, roll -3, costs 5)  ← chosen**
- B. Ignore it (55%, roll +0)
- C. Catch the spider (55%, roll +0)
- D. Post about it online (50%, roll -1)

🎲 **3 -3 = 0** → **High failure** (Money -2, 🐈‍⬛ A black cat crossed the path -1)

> You wait six hours in A&E and they send you home with a plaster.

**Effects:** Money -5, Health -5, Stress +2 · flags spider_bitten  
**Daily life:** Wages Money +6; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2  
**Now:** Happiness 64 (+1) · Health 90 (-3) · Fitness 50 · Intelligence 60 · Social 48 (-1) · Stress 25 (+3) · Money 6 (-4)

## Day 42 · Age 19 · Eviction Notice
`eviction` · crisis · Sharing a flat, income 6/day, rent 5/day

- A. Ask family for help (55%, roll +0)
- B. Move in with a friend (60%, roll +1)
- C. Take any job you can find (55%, roll +0)
- D. Sell your belongings (60%, roll +1)
- **E. Ignore it and hope for the best (55%, roll +0)  ← chosen**

🎲 **14 +0 = 14** → **Mild success** (no modifiers)

> The landlord gives you another month, but now knocks every Monday to 'see how things are going'.

**Effects:** Money +2, Stress -1, Happiness +1  
**Daily life:** Wages Money +6; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2  
**Now:** Happiness 66 (+2) · Health 92 (+2) · Fitness 50 · Intelligence 60 · Social 47 (-1) · Stress 25 · Money 9 (+3)

## Day 43 · Age 19 · The Magician Who Won't Stop
`date_magician` · dating_disasters · Sharing a flat, income 6/day, rent 5/day

- **A. Do a trick back (55%, roll +0)  ← chosen**
- B. Volunteer for everything (60%, roll +1)
- C. Make yourself disappear (55%, roll +0)
- D. Ask for a normal chat (55%, roll +0)
- E. 🎲 Let fate decide

🎲 **14 +0 = 14** → **Mild success** (Course certificate +1, Gaming PC +1, Very easily bored -2)

> The coin comes out of Marvello's ear, then rolls under the table. Marvello is charmed anyway and asks to see you again.

**Effects:** Happiness +5, Social +3, Money +2 · sets partner = dating  
**Daily life:** Wages Money +6; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -1  
**Now:** Happiness 72 (+6) · Health 94 (+2) · Fitness 50 · Intelligence 60 · Social 49 (+2) · Stress 26 (+1) · Money 11 (+2)
**Life change:** Sharing a flat, income 6/day, rent 5/day, Dating (Harley)

🌱 *Meet Harley: Outgoing, Curious, Driven, Thrifty · Getting along*

🏃 **Activities: Hunt for a better job** · 🎲 20 -3 = 17 → Extreme success  
> A rival company headhunts you with a big salary, a window seat and a welcome cake with your face on it. You hand in your notice with a grin.

**Effects:** Stress +7, Happiness +11 · sets income = 10

## Day 44 · Age 19 · The Glowing Mushroom
`food_mystery_mushroom` · food_disasters · Sharing a flat, income 10/day, rent 5/day, Dating (Harley)

- A. Eat the whole thing (65%, roll +2)
- B. Just give it a little lick (85%, roll +6, easy)
- C. Sell it to a fancy restaurant (60%, roll +1)
- **D. Put it back and walk away (65%, roll +2)  ← chosen**

🎲 **11 +2 = 13** → **Mild success** (Stress +1, In high spirits +1)

> You walk away, mostly calm, though you glance back twice. It's still humming.

**Effects:** Stress -2  
**Daily life:** Wages Money +10; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -4  
**Now:** Happiness 81 (-2) · Health 96 (+2) · Fitness 50 · Intelligence 60 · Social 48 (-1) · Stress 32 (-1) · Money 15 (+4)

## Day 45 · Age 19 · Your First Summer Job
`summer_job` · work · Sharing a flat, income 10/day, rent 5/day, Dating (Harley)

- **A. Work at a restaurant (55%, roll +0)  ← chosen**
- B. Work at a supermarket (85%, roll +6, easy)
- C. Enjoy your summer (60%, roll +1, costs 5)
- D. 🎲 Let fate decide
- ~~Start a small business~~ (locked: money 15 < 20)

🎲 **9 +0 = 9** → **Mild failure** (Social, Health +1, Very couch potato -2, In high spirits +1)

> You drop a tray on day two and spend the rest of summer washing up. Your fingers are wrinkly until October.

**Effects:** Stress +5, Money -7, Social -1  
**Daily life:** Wages Money +10; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -3  
**Now:** Happiness 80 (-1) · Health 98 (+2) · Fitness 50 · Intelligence 60 · Social 46 (-2) · Stress 38 (+6) · Money 12 (-3)

## Day 46 · Age 19 · The Very Nice Neighbour
`neighbour_too_friendly` · neighbours · Sharing a flat, income 10/day, rent 5/day, Dating (Harley)

- A. Confront him directly (60%, roll +1)
- B. Out-nice him (70%, roll +3)
- C. Investigate at night (60%, roll +1)
- **D. Just enjoy the casseroles (65%, roll +2)  ← chosen**

🎲 **12 +2 = 14** → **Mild success** (Stress +1, In high spirits +1)

> The casseroles are delicious, but it's always the same one. Day forty-two of lentil hotpot. You're healthy, if a little bored.

**Effects:** Health +3, Happiness +3, Stress -2  
**Daily life:** Wages Money +10; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4  
**Now:** Happiness 81 (+1) · Health 100 (+2) · Fitness 50 · Intelligence 60 · Social 45 (-1) · Stress 37 (-1) · Money 16 (+4)

## Day 47 · Age 19 · Something Went Ping
`fitness_gym_injury` · fitness · Sharing a flat, income 10/day, rent 5/day, Dating (Harley)

- **A. Rest it properly (65%, roll +2)  ← chosen**
- B. Train through the pain (60%, roll +1)
- C. See a physio (65%, roll +2, costs 15)

🎲 **9 +2 = 11** → **Mild success** (Health +3, Very couch potato -2, In high spirits +1)

> It heals slowly. You walk like a cowboy for a week, but it heals.

**Effects:** Health -5, Fitness -5, Stress -2 · flags -gym_regular  
**Daily life:** Wages Money +10; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -3  
**Now:** Happiness 80 (-1) · Health 97 (-3) · Fitness 45 (-5) · Intelligence 60 · Social 44 (-1) · Stress 36 (-1) · Money 20 (+4)

🏃 **Activities: Hunt for a better job** · 🎲 8 -2 = 6 → Mild failure  
> You sneak out for an interview and come back to find your boss sitting at your desk. Neither of you mentions it. No new job.

**Effects:** Stress +7, Happiness -2

## Day 48 · Age 19 · The Great Spoon Debate
`net_spoon_war` · internet_fame · Sharing a flat, income 10/day, rent 5/day, Dating (Harley)

🌠 *Omen: A shooting star granted a wish (+5 to every roll)*

- A. Write a 40-page rebuttal (85%, roll +6)
- B. Challenge them to a soup-off (60%, roll +1, hard)
- **C. Switch to chopsticks (80%, roll +5)  ← chosen**
- D. Log off and go outside (80%, roll +5)

🎲 **2 +5 = 7** → **Mild failure** (Intelligence, Health +2, Course certificate +1, Gaming PC +1, Very easily bored -2, Very couch potato -2, ⚡ 🌠 A shooting star granted a wish +5)

> You give up after an hour and drink straight from the bowl. Someone films it. You are now a peasant AND a quitter.

**Effects:** Social -3, Happiness -3  
**Daily life:** Wages Money +10; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -2, Stress -1  
**Now:** Happiness 75 (-3) · Health 99 (+2) · Fitness 45 · Intelligence 60 · Social 40 (-4) · Stress 43 · Money 24 (+4)

🎂 *Birthday! Now 20.*

## Day 49 · Age 20 · Your Future Is Now (Your Job)
`job_fortune_cookie_writer` · weird_jobs · Sharing a flat, income 10/day, rent 5/day, Dating (Harley)

- A. Write genuinely wise fortunes (60%, roll +1)
- B. Make the fortunes oddly specific (70%, roll +3)
- **C. Copy-paste 'Help, I'm trapped' (55%, roll +0)  ← chosen**
- D. Hide a treasure map in them (55%, roll +0)

🎲 **8 +0 = 8** → **Mild failure** (no modifiers)

> A few diners report it, and a very patient police officer pops round to check you're all right. You are. You give them a cookie.

**Effects:** Stress +3, Money -2  
**Daily life:** Wages Money +10; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +1; Everyday life Happiness -2, Stress -1  
**Now:** Happiness 75 · Health 100 (+1) · Fitness 45 · Intelligence 60 · Social 39 (-1) · Stress 46 (+3) · Money 26 (+2)

🌱 *🌧️ In a slump: 2 failures in a row. -1 to every roll until something works.*

## Day 50 · Age 20 · Meet the Parents
`rel_meet_the_parents` · relationships · Sharing a flat, income 10/day, rent 5/day, Dating (Harley)

🥠 *Omen: An ominous fortune cookie (-1 to every roll)*

- A. Join the dance-off (20%, roll -7, hard)
- **B. Bring an impressive gift (60%, roll +1, easy, costs 10)  ← chosen**
- C. Talk about anything but dancing (45%, roll -2)
- D. Fake a sprained ankle (45%, roll -2)

🎲 **8 +1 = 9** → **Mild failure** (Social -1, Cautious +1, In a slump (2 in a row) -1, 🥠 An ominous fortune cookie -1, Easy option +3)

> You drop the vase on the doorstep. They're very nice about it and glue it back together. It sits on the mantelpiece, leaking.

**Effects:** Money -10, Social -2, Stress +1  
**Daily life:** Wages Money +10; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -2, Stress -1  
**Now:** Happiness 75 · Health 100 · Fitness 45 · Intelligence 60 · Social 36 (-3) · Stress 47 (+1) · Money 20 (-6)

## Day 51 · Age 20 · The Mascot of Defeat
`job_failing_mascot` · weird_jobs · Sharing a flat, income 10/day, rent 5/day, Dating (Harley)

- **A. Do an inspirational dance (55%, roll +0)  ← chosen**
- B. Start a fight with their mascot (55%, roll +0)
- C. Secretly coach the team (55%, roll +0)
- D. Hide inside the costume (50%, roll -1)
- E. 🎲 Let fate decide

🎲 **1 +0 = 1** → **Extreme failure** (Health, Happiness +2, Cheerful +1, Very couch potato -2, In a slump (3 in a row) -1)

> Your dance is so frantic you set off the stadium sprinklers. The pitch floods, the match is abandoned and the Turnips somehow lose 3-0 anyway.

**Effects:** Happiness -10, Social -7  
**Daily life:** Wages Money +10; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Social +2, Stress -1  
**Now:** Happiness 67 (-8) · Health 100 · Fitness 45 · Intelligence 60 · Social 30 (-6) · Stress 47 · Money 24 (+4)

## Day 52 · Age 20 · The Lottery Ticket
`money_lottery_ticket` · money_madness · Sharing a flat, income 10/day, rent 5/day, Dating (Harley)

🪐 *Omen: Mercury is in retrograde (-1 to every roll)*

- A. Buy a lottery ticket (55%, roll +0, costs 5)
- **B. Buy a scratchcard instead (55%, roll +0, costs 5)  ← chosen**
- C. Hand the found ticket to the stranger (40%, roll -3)
- D. Walk past and keep your money (45%, roll -2)
- E. 🎲 Let fate decide

🎲 **4 +0 = 4** → **High failure** (Happiness +1, Cheerful +1, In a slump (4 in a row) -1, 🪐 Mercury is in retrograde -1)

> Nothing. You scratch the back too, just in case. Still nothing, plus the small print, which you now know by heart.

**Effects:** Money -5, Happiness -3  
**Daily life:** Wages Money +10; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Social +1, Stress -1  
**Now:** Happiness 66 (-1) · Health 100 · Fitness 45 · Intelligence 60 · Social 30 · Stress 47 · Money 23 (-1)

🏃 **Activities: Pay for a gym session** · 🎲 6 -1 = 5 → High failure  
> You forget your trainers and train in your work shoes. Every step squeaks. Everyone hears. Nobody forgets.

**Effects:** Money -10, Happiness -5 · flags gym_regular

## Day 53 · Age 20 · The Great Cheese Chase
`sport_cheese_chase` · sports_and_competitions · Sharing a flat, income 10/day, rent 5/day, Dating (Harley)

- A. Sprint after the cheese (35%, roll -4, hard, ☠️ deadly)
- **B. Roll down like a log (50%, roll -1)  ← chosen**
- C. Bring a snowboard (50%, roll -1)
- D. Run the cheese betting stall (65%, roll +2, easy)
- E. 🎲 Let fate decide

🎲 **11 -1 = 10** → **Mild success** (Health, Stress +2, Very couch potato -2, In a slump (5 in a row) -1)

> You roll straight down and finish third. You can't stand up for twenty minutes, but you get a bronze medal and a lot of applause.

**Effects:** Happiness +5, Stress -3  
**Daily life:** Wages Money +10; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Social +1, Stress -1  
**Now:** Happiness 68 (+7) · Health 100 · Fitness 45 · Intelligence 60 · Social 30 · Stress 44 (-3) · Money 17 (+4)

🌱 *The slump is over.*

## Day 54 · Age 20 · The Goose Remembers
`pet_goose_vendetta` · pets_and_animals · Sharing a flat, income 10/day, rent 5/day, Dating (Harley)

- **A. Offer a peace loaf (60%, roll +1)  ← chosen**
- B. Challenge it to a duel (40%, roll -3, hard, ☠️ deadly)
- C. Hire a goose lawyer (50%, roll -1, costs 10)
- D. Move to another town (55%, roll +0)

🎲 **7 +1 = 8** → **Mild failure** (Cheerful +1)

> The goose eats the loaf, honks once and stays on the bonnet. You only get your keys back when it falls asleep three hours later.

**Effects:** Happiness -3, Stress +3  
**Daily life:** Wages Money +10; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Social +1, Stress -1  
**Now:** Happiness 67 (-1) · Health 100 · Fitness 45 · Intelligence 60 · Social 30 · Stress 47 (+3) · Money 21 (+4)

🏃 **Activities: Hunt for a better job** · 🎲 20 -3 = 17 → Extreme success  
> A rival company headhunts you with a big salary, a window seat and a welcome cake with your face on it. You hand in your notice with a grin.

**Effects:** Stress +7, Happiness +11 · sets income = 14

## Day 55 · Age 20 · The Oddly Specific Fortune Teller
`super_specific_fortune` · supernatural · Sharing a flat, income 14/day, rent 5/day, Dating (Harley)

- A. Accept the sandwich (65%, roll +2)
- **B. Refuse the sandwich (55%, roll +0)  ← chosen**
- C. Ask Zelda for more details (55%, roll +0)
- D. Become a fortune teller too (55%, roll +0)
- E. 🎲 Let fate decide

🎲 **6 +0 = 6** → **Mild failure** (no modifiers)

> You refuse, and for a week every sandwich you buy is slightly damp. Not a curse, exactly. More of a theme.

**Effects:** Happiness -3, Stress +3  
**Daily life:** Wages Money +14; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -2, Social +1, Stress -3  
**Now:** Happiness 75 (-3) · Health 100 · Fitness 45 · Intelligence 60 · Social 30 · Stress 55 (+1) · Money 29 (+8)

🌱 *🌧️ In a slump: 2 failures in a row. -1 to every roll until something works.*

🏃 **Activities: Go for a run** · 🎲 9 -1 = 8 → Mild failure  
> You get a stitch after four minutes and spend the rest of the run pretending to look at birds.

**Effects:** Happiness -2

## Day 56 · Age 20 · The Worst Ghost in Britain
`ghost_bad_haunter` · supernatural · Sharing a flat, income 14/day, rent 5/day, Dating (Harley)

- A. Give him haunting lessons (50%, roll -1)
- B. Pretend to be terrified (55%, roll +0)
- C. Charge tourists to see him (45%, roll -2)
- **D. Introduce him to a dating app (45%, roll -2)  ← chosen**

🎲 **14 -2 = 12** → **Mild success** (Social -1, In a slump (2 in a row) -1)

> Gerald goes on a lovely date, then gets ghosted. By a ghost. He seems to think that's normal and is hopeful about Thursday.

**Effects:** Happiness +5, Stress -2  
**Daily life:** Wages Money +14; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -2, Social +1, Stress -2  
**Now:** Happiness 78 (+5) · Health 100 · Fitness 45 · Intelligence 60 · Social 30 · Stress 52 (-3) · Money 37 (+8)

🌱 *The slump is over.*

## Day 57 · Age 20 · The Prophecy of the Soggy Sandwich
`net_post_cult` · internet_fame · Sharing a flat, income 14/day, rent 5/day, Dating (Harley)

- A. Accept the role of Prophet (60%, roll +1)
- B. Explain it meant nothing (60%, roll +1)
- C. Reveal what the sandwich did (55%, roll +0)
- **D. Eat the shrine (60%, roll +1)  ← chosen**

🎲 **11 +1 = 12** → **Mild success** (Health +3, Very couch potato -2)

> You eat half the shrine, then get full. The Sandwichites display the rest in a glass case as 'holy leftovers'.

**Effects:** Health +3, Happiness +3, Stress -2 · flags cult_following  
**Daily life:** Wages Money +14; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3, Social +1, Stress -2  
**Now:** Happiness 80 (+2) · Health 100 · Fitness 45 · Intelligence 60 · Social 30 · Stress 49 (-3) · Money 45 (+8)

## Day 58 · Age 20 · The Parrot Will See You Now
`job_parrot_interview` · weird_jobs · Sharing a flat, income 14/day, rent 5/day, Dating (Harley)

- **A. Answer every question seriously (60%, roll +1)  ← chosen**
- B. Squawk back at him (70%, roll +3)
- C. Bribe him with a cracker (55%, roll +0)
- D. Ask who's interviewing who (65%, roll +2)
- E. 🎲 Let fate decide

🎲 **2 +1 = 3** → **High failure** (Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> Halfway through your answer, Mr Pickles says 'BORING' eleven times, then eats your CV. HR reviews the footage and agrees with the parrot.

**Effects:** Money -7, Intelligence -3, Happiness -3  
**Daily life:** Wages Money +14; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -2, Social +1, Stress -1  
**Now:** Happiness 77 (-3) · Health 100 · Fitness 45 · Intelligence 57 (-3) · Social 30 · Stress 49 · Money 46 (+1)

🎂 *Birthday! Now 21.*

## Day 59 · Age 21 · The University Decision
`university` · college · Sharing a flat, income 14/day, rent 5/day, Dating (Harley)

- A. Go to university (55%, roll +0, costs 10)
- B. Get a full-time job (60%, roll +1)
- **C. Travel for a year (35%, roll -4, hard, costs 15)  ← chosen**
- D. Take a year off (70%, roll +3)

🎲 **13 -4 = 9** → **Mild failure** (Money, Social -1, Online cult following +1, Cautious -1, Hard option -3)

> You get as far as the first country, love it, and run out of money there. You come home early, but tanned.

**Effects:** Money -15, Happiness -11, Social -5  
**Daily life:** Wages Money +14; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Social +3, Stress -1  
**Now:** Happiness 68 (-9) · Health 100 · Fitness 45 · Intelligence 57 · Social 27 (-3) · Stress 49 · Money 39 (-7)

🌱 *🌧️ In a slump: 2 failures in a row. -1 to every roll until something works.*

## Day 60 · Age 21 · Behind the Wheel
`behind_the_wheel` · adolescence · Sharing a flat, income 14/day, rent 5/day, Dating (Harley)

- A. Pay for proper lessons (70%, roll +3, easy, costs 10)
- B. Let a parent teach you (50%, roll -1)
- **C. Teach yourself in a car park (50%, roll -1)  ← chosen**
- D. Don't bother (65%, roll +2, easy)

🎲 **17 -1 = 16** → **High success** (Intelligence, Health +2, Course certificate +1, Gaming PC +1, Very easily bored -2, Very couch potato -2, In a slump (2 in a row) -1)

> You become a surprisingly confident driver.

**Effects:** Happiness +5, Intelligence +3, Stress -3  
**Daily life:** Wages Money +14; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -1, Social +2, Stress -1  
**Now:** Happiness 74 (+6) · Health 100 · Fitness 45 · Intelligence 60 (+3) · Social 28 (+1) · Stress 46 (-3) · Money 47 (+8)

🌱 *The slump is over.*

## Day 61 · Age 21 · The Proposal
`rel_proposal` · relationships · Sharing a flat, income 14/day, rent 5/day, Dating (Harley)

- A. Hot-air balloon at sunrise (45%, roll -2, hard, costs 15)
- **B. Ring in a slice of cake (55%, roll +0)  ← chosen**
- C. Organise a flash mob (60%, roll +1, costs 10)
- D. Not yet (75%, roll +4, easy)

🎲 **8 +0 = 8** → **Mild failure** (Social -1, Online cult following +1)

> They find the ring with their tongue and spit it into a napkin, which the waiter throws away. They say 'find it first, then ask'.

**Effects:** Stress +3, Money -5  
**Daily life:** Wages Money +14; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -1, Social +2, Stress -1  
**Now:** Happiness 75 (+1) · Health 100 · Fitness 45 · Intelligence 60 · Social 29 (+1) · Stress 49 (+3) · Money 50 (+3)

## Day 62 · Age 21 · The Secret Gift Exchange
`season_festive_secret_gift` · seasonal · Sharing a flat, income 14/day, rent 5/day, Dating (Harley)

- A. Hunt down the perfect gift (60%, roll +1, costs 10)
- B. Regift something from the cupboard (55%, roll +0)
- **C. Make something by hand (65%, roll +2)  ← chosen**
- D. Swap names with your best friend (55%, roll +0)
- E. 🎲 Let fate decide

🎲 **18 +2 = 20** → **High success** (Intelligence, Happiness +1, Course certificate +1, Gaming PC +1, Cheerful +1, Very easily bored -2)

> Your homemade jar of spiced biscuits and handwritten card is a huge hit. They keep the card on their fridge until March.

**Effects:** Social +7, Happiness +7  
**Daily life:** Wages Money +14; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3, Stress -1  
**Now:** Happiness 81 (+6) · Health 100 · Fitness 45 · Intelligence 60 · Social 35 (+6) · Stress 49 · Money 58 (+8)

## Day 63 · Age 21 · Your First Summer Job
`summer_job` · work · Sharing a flat, income 14/day, rent 5/day, Dating (Harley)

- A. Work at a restaurant (60%, roll +1)
- **B. Work at a supermarket (85%, roll +6, easy)  ← chosen**
- C. Start a small business (40%, roll -3, hard)
- D. Enjoy your summer (60%, roll +1, costs 5)

🎲 **2 +6 = 8** → **Mild failure** (Health +3, Very couch potato -2, Cautious +1, In high spirits +1, Easy option +3)

> You spend the summer stacking tins of beans. It's quiet, the pay is low and you dream about beans every night.

**Effects:** Stress +3, Money -3  
**Daily life:** Wages Money +14; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3, Social +1, Stress -2  
**Now:** Happiness 80 (-1) · Health 100 · Fitness 45 · Intelligence 60 · Social 35 · Stress 51 (+2) · Money 63 (+5)

## Day 64 · Age 21 · The Starter Has Started
`food_sentient_sourdough` · food_disasters · Sharing a flat, income 14/day, rent 5/day, Dating (Harley)

- A. Bake it immediately (60%, roll +1)
- **B. Adopt it as family (70%, roll +3)  ← chosen**
- C. Enter it in a talent show (60%, roll +1)
- D. Flee the kitchen (60%, roll +1)

🎲 **10 +3 = 13** → **Mild success** (Happiness, Stress +1, Cheerful +1, In high spirits +1)

> Doughreen is lovely, but grows a bit every time you hug it. Your hallway is now mostly Doughreen.

**Effects:** Happiness +5, Stress -3  
**Daily life:** Wages Money +14; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social +1, Stress -1  
**Now:** Happiness 83 (+3) · Health 100 · Fitness 45 · Intelligence 60 · Social 35 · Stress 48 (-3) · Money 71 (+8)

## Day 65 · Age 21 · Grandma Goes Pro
`family_extreme_grandparent` · family_chaos · Sharing a flat, income 14/day, rent 5/day, Dating (Harley)

🧂 *Omen: Somebody spilled the salt (-1 to every roll)*

- A. Join her team (35%, roll -4, hard)
- B. Be her hype person (55%, roll +0)
- C. Stage an intervention (60%, roll +1)
- **D. Ask for a cut of her money (60%, roll +1)  ← chosen**

🎲 **20 +1 = 21** → **Extreme success** (Online cult following +1, In high spirits +1, 🧂 Somebody spilled the salt -1)

> Nana laughs so hard she drops her headset, then hands you a fat envelope, a gaming chair and a small share in the energy drink company.

**Effects:** Money +15, Happiness +7  
**Daily life:** Wages Money +14; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social +1, Stress -1  
**Now:** Happiness 87 (+4) · Health 100 · Fitness 45 · Intelligence 60 · Social 35 · Stress 48 · Money 94 (+23)

## Day 66 · Age 21 · The Perpetual Motion Machine
`invent_perpetual_motion` · inventions · Sharing a flat, income 14/day, rent 5/day, Dating (Harley)

- A. Switch it on properly (45%, roll -2, hard)
- B. Patent it first (65%, roll +2, costs 10)
- C. Show it to your best friend (60%, roll +1)
- **D. Smash it with a hammer (60%, roll +1)  ← chosen**

🎲 **6 +1 = 7** → **Mild failure** (In high spirits +1)

> Every piece keeps spinning on its own. You now have twelve smaller machines.

**Effects:** Stress +3  
**Daily life:** Wages Money +14; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social +1, Stress -2  
**Now:** Happiness 85 (-2) · Health 100 · Fitness 45 · Intelligence 60 · Social 35 · Stress 50 (+2) · Money 102 (+8)

## Day 67 · Age 21 · Snowed In (Literally)
`season_festive_snow_globe` · seasonal · Sharing a flat, income 14/day, rent 5/day, Dating (Harley)

- **A. Shake your way out (65%, roll +2)  ← chosen**
- B. Befriend the tiny snowman (60%, roll +1)
- C. Wave for help (65%, roll +2)
- D. Enjoy the snow globe life (70%, roll +3)

🎲 **16 +2 = 18** → **High success** (Health +3, Very couch potato -2, In high spirits +1)

> You rock the globe until it tips over and the lid pops off. You tumble out onto the market cobbles, full-sized and only slightly glittery.

**Effects:** Happiness +7, Health +5  
**Daily life:** Wages Money +14; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social +1, Stress -2  
**Now:** Happiness 89 (+4) · Health 100 · Fitness 45 · Intelligence 60 · Social 35 · Stress 49 (-1) · Money 110 (+8)

## Day 68 · Age 21 · Waking Up Different
`spider_powers` · mutant_spider · Sharing a flat, income 14/day, rent 5/day, Dating (Harley)

- A. Test your limits (70%, roll +3)
- **B. Keep it a secret (80%, roll +5, easy)  ← chosen**
- C. Tell your best friend (60%, roll +1)
- D. Win money at arm wrestling (60%, roll +1)

🎲 **18 +5 = 23** → **High success** (Course certificate +1, Gaming PC +1, Very easily bored -2, Cautious +1, In high spirits +1, Easy option +3)

> You keep your powers under control and nobody suspects a thing.

**Effects:** Stress -3, Intelligence +3 · flags spider_powers  
**Daily life:** Wages Money +14; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social +1, Intelligence -1, Stress -1  
**Now:** Happiness 87 (-2) · Health 100 · Fitness 45 · Intelligence 62 (+2) · Social 35 · Stress 46 (-3) · Money 118 (+8)

🎂 *Birthday! Now 22.*

🏆 **With Great Power**: Gain spider powers before turning 25

🛒 **The shop: Buy a second-hand car** · 🎲 9 +1 = 10 → Mild success  
> The car runs beautifully, but the radio is stuck on a station that only plays brass bands. It's yours now, tubas and all.

**Effects:** Money -50, Happiness +3 · flags item_car

## Day 69 · Age 22 · The Volcano Wing Challenge
`food_chilli_contest` · food_disasters · Sharing a flat, income 14/day, rent 5/day, Dating (Harley)

🪞 *Omen: A mirror broke this morning (-2 to every roll)*

- A. Eat all twelve wings (40%, roll -3, hard, ☠️ deadly)
- **B. Smuggle in a pint of milk (55%, roll +0)  ← chosen**
- C. Bribe the chef (60%, roll +1, costs 10)
- D. Become the commentator (70%, roll +3)

🎲 **5 +0 = 5** → **High failure** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1, 🪞 A mirror broke this morning -2)

> The milk carton bursts mid-challenge, live on the pub's video stream. You are disqualified and now known locally as 'the Milk Bandit'.

**Effects:** Social -5, Happiness -5  
**Daily life:** Wages Money +14; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social +1, Intelligence -1, Stress -1  
**Now:** Happiness 83 (-7) · Health 100 · Fitness 45 · Intelligence 61 (-1) · Social 30 (-5) · Stress 46 · Money 74 (+6)

## Day 70 · Age 22 · The Great Thermostat War
`rel_thermostat_war` · relationships · Sharing a flat, income 14/day, rent 5/day, Dating (Harley)

- **A. Couples counselling (85%, roll +6, easy, costs 10)  ← chosen**
- B. Make a spreadsheet of grievances (65%, roll +2)
- C. Storm out dramatically (45%, roll -2, hard)
- D. Apologise with interpretive dance (75%, roll +4)

🎲 **15 +6 = 21** → **High success** (Social, Stress -1, Online cult following +1, Second-hand car +1, Cautious +1, In high spirits +1, Easy option +3)

> The counsellor helps you see it was never about the thermostat. You leave holding hands, at 20 degrees exactly.

**Effects:** Money -10, Stress -5, Happiness +3  
**Daily life:** Wages Money +14; Driven at work Money +1; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social +1, Intelligence -1  
**Now:** Happiness 84 (+1) · Health 100 · Fitness 45 · Intelligence 60 (-1) · Social 30 · Stress 42 (-4) · Money 70 (-4)

## Day 71 · Age 22 · The Big Promotion
`work_promotion` · work · Sharing a flat, income 14/day, rent 5/day, Dating (Harley)

- A. Present a brilliant plan (65%, roll +2)
- B. Out-schmooze Derek (65%, roll +2)
- C. Let Derek have it (65%, roll +2)
- **D. Threaten to quit (70%, roll +3)  ← chosen**

🎲 **13 +3 = 16** → **High success** (Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> They panic and double your raise. You're now the most expensive person on your floor.

**Effects:** Stress +7, Happiness +7 · sets income = 22  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social +1, Stress -1  
**Now:** Happiness 88 (+4) · Health 100 · Fitness 45 · Intelligence 60 · Social 30 · Stress 49 (+7) · Money 85 (+15)
**Life change:** Sharing a flat, income 22/day, rent 5/day, Dating (Harley)

🏃 **Activities: Go for a run** · 🎲 7 +3 = 10 → Mild success  
> You run to the end of the road and walk back, but you did run. Technically.

**Effects:** Fitness +2, Happiness +2

## Day 72 · Age 22 · Finals Week
`finals_week` · college · Sharing a flat, income 22/day, rent 5/day, Dating (Harley)

- A. Pull all-nighters (70%, roll +3)
- B. Make a study schedule (60%, roll +1)
- **C. Drop the hardest class (60%, roll +1, costs 5)  ← chosen**
- ~~Join a study group~~ (locked: social 30 < 35)

🎲 **18 +1 = 19** → **High success** (In high spirits +1)

> With one exam gone, you do well in the other two.

**Effects:** Intelligence -3, Money -5, Stress -10  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social +1  
**Now:** Happiness 87 (-3) · Health 100 · Fitness 47 · Intelligence 57 (-3) · Social 30 · Stress 40 (-9) · Money 95 (+10)

🏃 **Activities: Study at the library** · 🎲 13 +1 = 14 → Mild success  
> You learn quite a lot, mostly about the man at the next table who reads with his lips moving.

**Effects:** Intelligence +2, Stress -1

## Day 73 · Age 22 · The Great Cheese Chase
`sport_cheese_chase` · sports_and_competitions · Sharing a flat, income 22/day, rent 5/day, Dating (Harley)

- A. Sprint after the cheese (55%, roll +0, hard, ☠️ deadly)
- **B. Roll down like a log (70%, roll +3)  ← chosen**
- C. Bring a snowboard (70%, roll +3)
- D. Run the cheese betting stall (80%, roll +5, easy)

🎲 **7 +3 = 10** → **Mild success** (Health, Stress +2, Spider powers +2, Very couch potato -2, In high spirits +1)

> You roll straight down and finish third. You can't stand up for twenty minutes, but you get a bronze medal and a lot of applause.

**Effects:** Happiness +5, Stress -3  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social +1  
**Now:** Happiness 89 (+2) · Health 100 · Fitness 47 · Intelligence 59 · Social 30 · Stress 37 (-2) · Money 110 (+15)

🏃 **Activities: A big night out** · 🎲 8 +2 = 10 → Mild success  
> A fun night, though your feet hurt from the new shoes and you lost your jacket. Worth it, mostly.

**Effects:** Money -10, Social +3, Happiness +2, Stress -2

## Day 74 · Age 22 · Mutiny on the Golden Years
`travel_pensioner_cruise` · travel_mishaps · Sharing a flat, income 22/day, rent 5/day, Dating (Harley)

🥠 *Omen: An ominous fortune cookie (-1 to every roll)*

- A. Join the mutiny (65%, roll +2)
- **B. Lead a counter-mutiny (50%, roll -1, hard)  ← chosen**
- C. Negotiate peace (60%, roll +1)
- D. Hide in the sauna (70%, roll +3)
- E. 🎲 Let fate decide

🎲 **6 -1 = 5** → **High failure** (Health, Social +1, Online cult following +1, Second-hand car +1, Spider powers +2, Very couch potato -2, Cautious -1, In high spirits +1, 🥠 An ominous fortune cookie -1, Hard option -3)

> The pensioners see you coming from a mile away. They have been doing this since before you were born. You are tied up with a very nice scarf.

**Effects:** Stress +5, Health -10, Happiness -5  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -4, Social +1  
**Now:** Happiness 84 (-7) · Health 92 (-8) · Fitness 47 · Intelligence 59 · Social 33 · Stress 41 (+6) · Money 115 (+15)

🏃 **Activities: A big night out** · 🎲 9 +2 = 11 → Mild success  
> A fun night, though your feet hurt from the new shoes and you lost your jacket. Worth it, mostly.

**Effects:** Money -10, Social +3, Happiness +2, Stress -2

## Day 75 · Age 22 · The Accidental Parade
`travel_accidental_parade` · travel_mishaps · Sharing a flat, income 22/day, rent 5/day, Dating (Harley)

🐈‍⬛ *Omen: A black cat crossed the path (-1 to every roll)*

- A. Wave like royalty (75%, roll +4)
- B. Do a dance routine (70%, roll +3)
- C. Quietly slip away (60%, roll +1)
- **D. Sell the sash online (55%, roll +0)  ← chosen**

🎲 **6 +0 = 6** → **Mild failure** (Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1, 🐈‍⬛ A black cat crossed the path -1)

> The sash sells for 50p plus £4 postage, and the buyer leaves you one star for 'smelling of marrow'.

**Effects:** Money -5, Happiness -2  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -4  
**Now:** Happiness 82 (-4) · Health 94 (+2) · Fitness 47 · Intelligence 59 · Social 35 (-1) · Stress 40 (+1) · Money 115 (+10)

🌱 *🌧️ In a slump: 2 failures in a row. -1 to every roll until something works.*

## Day 76 · Age 22 · Mistaken for a Pro
`sport_mistaken_athlete` · sports_and_competitions · Sharing a flat, income 22/day, rent 5/day, Dating (Harley)

- A. Play like your life depends on it (55%, roll +0, hard)
- B. Become the goalkeeper (65%, roll +2)
- C. Fake an injury immediately (60%, roll +1)
- **D. Sign the contract quickly (55%, roll +0)  ← chosen**

🎲 **7 +0 = 7** → **Mild failure** (Course certificate +1, Gaming PC +1, Very easily bored -2, In a slump (2 in a row) -1, In high spirits +1)

> The club notices the signature doesn't match. They tear up the contract and charge you for the kit.

**Effects:** Money -7, Stress +2  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -3, Social +1  
**Now:** Happiness 81 (-1) · Health 96 (+2) · Fitness 47 · Intelligence 59 · Social 35 · Stress 43 (+3) · Money 123 (+8)

## Day 77 · Age 22 · Finals Week
`finals_week` · college · Sharing a flat, income 22/day, rent 5/day, Dating (Harley)

- **A. Pull all-nighters (65%, roll +2)  ← chosen**
- B. Make a study schedule (60%, roll +1)
- C. Join a study group (65%, roll +2)
- D. Drop the hardest class (55%, roll +0, costs 5)

🎲 **18 +2 = 20** → **High success** (Health, Intelligence +2, Course certificate +1, Gaming PC +1, Spider powers +2, Very easily bored -2, Very couch potato -2, In a slump (3 in a row) -1, In high spirits +1)

> Fuelled by energy drinks, you somehow ace all three.

**Effects:** Health -7, Stress +7, Intelligence +10  
**Daily life:** Wages Money +22; Clever at work Money +4; Driven at work Money +2; Rent and bills Money -5; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -3, Social +1, Intelligence -1, Stress -2  
**Now:** Happiness 80 (-1) · Health 91 (-5) · Fitness 47 · Intelligence 68 (+9) · Social 35 · Stress 49 (+6) · Money 142 (+19)

🌱 *The slump is over.*

## Day 78 · Age 22 · The Proposal
`rel_proposal` · relationships · Sharing a flat, income 22/day, rent 5/day, Dating (Harley)

- **A. Hot-air balloon at sunrise (50%, roll -1, hard, costs 15)  ← chosen**
- B. Ring in a slice of cake (65%, roll +2)
- C. Organise a flash mob (70%, roll +3, costs 10)
- D. Not yet (80%, roll +5, easy)

🎲 **17 -1 = 16** → **High success** (Happiness, Stress +1, Cheerful +1, Cautious -1, In high spirits +1, Hard option -3)

> The sun rises, you kneel, they say yes, and a flock of geese flies past in a heart shape. Probably a coincidence.

**Effects:** Money -15, Happiness +15, Stress -7 · sets partner = married · follow-up `rel_wedding_day` on day 83  
**Daily life:** Wages Money +22; Clever at work Money +4; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -1; Work Stress +1; Married life Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -5, Social +1, Intelligence -1  
**Now:** Happiness 92 (+12) · Health 93 (+2) · Fitness 47 · Intelligence 67 (-1) · Social 35 · Stress 43 (-6) · Money 146 (+4)
**Life change:** Sharing a flat, income 22/day, rent 5/day, Married (Harley)

🎂 *Birthday! Now 23.*

🏆 **Living the Dream**: Reach 90 happiness

## Day 79 · Age 23 · The Great Thermostat War
`rel_thermostat_war` · relationships · Sharing a flat, income 22/day, rent 5/day, Married (Harley)

- A. Couples counselling (90%, roll +7, easy, costs 10)
- B. Make a spreadsheet of grievances (65%, roll +2)
- **C. Storm out dramatically (50%, roll -1, hard)  ← chosen**
- D. Apologise with interpretive dance (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **1 -1 = 0** → **Extreme failure** (Online cult following +1, Second-hand car +1, Cautious -1, In high spirits +1, Hard option -3)

> You slam the door so hard the thermostat falls off the wall. Harley keeps it, the padlock and the good duvet. It's over.

**Effects:** Happiness -15, Stress +10 · sets partner = single  
**Daily life:** Wages Money +22; Clever at work Money +4; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -1; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -2, Social +1, Intelligence -1, Stress -2  
**Now:** Happiness 76 (-16) · Health 95 (+2) · Fitness 47 · Intelligence 66 (-1) · Social 35 · Stress 52 (+9) · Money 165 (+19)
**Life change:** Sharing a flat, income 22/day, rent 5/day

## Day 80 · Age 23 · The Sentient Toaster
`invent_sentient_toaster` · inventions · Sharing a flat, income 22/day, rent 5/day

- A. Negotiate a fair contract (65%, roll +2)
- B. Unplug it (60%, roll +1)
- **C. Put it on the internet (60%, roll +1)  ← chosen**
- D. Teach it philosophy (60%, roll +1)

🎲 **19 +1 = 20** → **High success** (Social -1, Online cult following +1, Second-hand car +1)

> Your video of Crumbles giving a speech about bread liberation gets millions of views. Crumbles gets a sponsorship deal with a jam company. You are its manager.

**Effects:** Money +10, Social +7  
**Daily life:** Wages Money +22; Clever at work Money +4; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -1; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -2, Intelligence -1, Stress -2  
**Now:** Happiness 75 (-1) · Health 97 (+2) · Fitness 47 · Intelligence 65 (-1) · Social 41 (+6) · Stress 51 (-1) · Money 194 (+29)

## Day 81 · Age 23 · Grandma Goes Pro
`family_extreme_grandparent` · family_chaos · Sharing a flat, income 22/day, rent 5/day

- **A. Join her team (35%, roll -4, hard)  ← chosen**
- B. Be her hype person (70%, roll +3)
- C. Stage an intervention (65%, roll +2)
- D. Ask for a cut of her money (65%, roll +2)

🎲 **9 -4 = 5** → **High failure** (Course certificate +1, Gaming PC +1, Very easily bored -2, Cautious -1, Hard option -3)

> You accidentally use the 'surrender' button 4 seconds in. Nana unfollows you on every platform and changes the Wi-Fi password.

**Effects:** Stress +5, Happiness -11, Social -7, Money -5  
**Daily life:** Wages Money +22; Clever at work Money +3; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -2; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Social +1, Intelligence -1, Stress -2  
**Now:** Happiness 65 (-10) · Health 99 (+2) · Fitness 47 · Intelligence 64 (-1) · Social 34 (-7) · Stress 55 (+4) · Money 206 (+12)

## Day 82 · Age 23 · The Great Cheese Chase
`sport_cheese_chase` · sports_and_competitions · Sharing a flat, income 22/day, rent 5/day

- A. Sprint after the cheese (50%, roll -1, hard, ☠️ deadly)
- **B. Roll down like a log (60%, roll +1)  ← chosen**
- C. Bring a snowboard (65%, roll +2)
- D. Run the cheese betting stall (80%, roll +5, easy)

🎲 **15 +1 = 16** → **High success** (Health, Stress +1, Spider powers +2, Very couch potato -2)

> Your aerodynamic roll is flawless. You reach the bottom before the cheese has even started. The judges are baffled but award you a medal.

**Effects:** Happiness +10, Stress -7  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -2; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +1; Everyday life Happiness -2, Social +1, Intelligence -1, Stress -1  
**Now:** Happiness 74 (+9) · Health 100 (+1) · Fitness 47 · Intelligence 63 (-1) · Social 34 · Stress 48 (-7) · Money 220 (+14)

## Day 83 · Age 23 · Snowed In (Literally)
`season_festive_snow_globe` · seasonal · Sharing a flat, income 22/day, rent 5/day

- A. Shake your way out (70%, roll +3)
- B. Befriend the tiny snowman (60%, roll +1)
- **C. Wave for help (65%, roll +2)  ← chosen**
- D. Enjoy the snow globe life (65%, roll +2)

🎲 **6 +2 = 8** → **Mild failure** (Online cult following +1, Second-hand car +1)

> People do notice you, but they think you're a clever animatronic. A crowd gathers to film you. You're out by evening and a minor internet meme.

**Effects:** Stress +5  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -2; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -1, Social +1, Intelligence -1, Stress -2  
**Now:** Happiness 74 · Health 100 · Fitness 47 · Intelligence 62 (-1) · Social 34 · Stress 52 (+4) · Money 234 (+14)

🏃 **Activities: A big night out** · 🎲 1 +1 = 2 → Extreme failure  
> You end up on stage in a talent contest you didn't enter, doing a dance you didn't know you knew. Nobody will tell you how it ended.

**Effects:** Money -10, Happiness -7 · follow-up `night_out_morning_after` on day 85

## Day 84 · Age 23 · Love in Aisle Five
`rel_love_in_aisle_five` · relationships · Sharing a flat, income 22/day, rent 5/day

- A. Offer to share it (60%, roll +1)
- B. Challenge them to a duel (50%, roll -1, hard)
- C. Write a poem on the receipt (60%, roll +1)
- **D. Let them have it (75%, roll +4, easy)  ← chosen**

🎲 **13 +4 = 17** → **High success** (Cautious +1, Easy option +3)

> They call after you and give you half anyway. You don't swap numbers, but you think about it for weeks.

**Effects:** Stress -3, Happiness +2  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -2; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -1, Social +1, Intelligence -1, Stress -1  
**Now:** Happiness 69 (+2) · Health 100 · Fitness 47 · Intelligence 61 (-1) · Social 34 · Stress 49 (-3) · Money 238 (+14)

## Day 85 · Age 23 · The Morning After
`night_out_morning_after` · friends · follow-up · Sharing a flat, income 22/day, rent 5/day

- A. Piece the night together (60%, roll +1)
- B. Apologise to everyone (60%, roll +1)
- **C. Stay in bed all day (70%, roll +3)  ← chosen**

🎲 **3 +3 = 6** → **Mild failure** (Health +3, Spider powers +2, Very couch potato -2)

> You try to sleep, but the phone buzzes every ten minutes. You give up and lie there feeling guilty.

**Effects:** Happiness -2  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -3; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Social +1, Intelligence -1, Stress -1  
**Now:** Happiness 68 (-1) · Health 100 · Fitness 47 · Intelligence 60 (-1) · Social 34 · Stress 49 · Money 251 (+13)

## Day 86 · Age 23 · The Very Nice Neighbour
`neighbour_too_friendly` · neighbours · Sharing a flat, income 22/day, rent 5/day

- **A. Confront him directly (65%, roll +2)  ← chosen**
- B. Out-nice him (70%, roll +3)
- C. Investigate at night (65%, roll +2)
- D. Just enjoy the casseroles (55%, roll +0)

🎲 **14 +2 = 16** → **High success** (Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2)

> There is a long pause. Then the coat whispers "three". You agree to keep their secret in exchange for unlimited casseroles.

**Effects:** Happiness +7, Health +7  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -3; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -2, Social +1, Stress -1  
**Now:** Happiness 74 (+6) · Health 100 · Fitness 47 · Intelligence 60 · Social 34 · Stress 49 · Money 264 (+13)

## Day 87 · Age 23 · The Glowing Mushroom
`food_mystery_mushroom` · food_disasters · Sharing a flat, income 22/day, rent 5/day

🍀 *Omen: A four-leaf clover (+2 to every roll)*

- A. Eat the whole thing (80%, roll +5)
- B. Just give it a little lick (95%, roll +8, easy)
- **C. Sell it to a fancy restaurant (70%, roll +3)  ← chosen**
- D. Put it back and walk away (65%, roll +2)

🎲 **6 +3 = 9** → **Mild failure** (Social -1, Online cult following +1, Second-hand car +1, 🍀 A four-leaf clover +2)

> The chef haggles you down to a free starter. You eat it. It's fine.

**Effects:** Money -7, Social -2  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -3; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -1, Social +1, Stress -1  
**Now:** Happiness 74 · Health 100 · Fitness 47 · Intelligence 60 · Social 32 (-2) · Stress 49 · Money 270 (+6)

## Day 88 · Age 23 · The Volcano Wing Challenge
`food_chilli_contest` · food_disasters · Sharing a flat, income 22/day, rent 5/day

- A. Eat all twelve wings (45%, roll -2, hard, ☠️ deadly)
- B. Smuggle in a pint of milk (60%, roll +1)
- **C. Bribe the chef (65%, roll +2, costs 10)  ← chosen**
- D. Become the commentator (70%, roll +3)

🎲 **14 +2 = 16** → **High success** (Online cult following +1, Second-hand car +1)

> The chef swaps your wings for barbecue ones. You win easily and feel only slightly guilty.

**Effects:** Money -10, Social +7, Stress -7  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -3; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -1  
**Now:** Happiness 74 · Health 100 · Fitness 47 · Intelligence 60 · Social 38 (+6) · Stress 43 (-6) · Money 273 (+3)

🎂 *Birthday! Now 24.*

## Day 89 · Age 24 · The Great Reunion Cook-Off
`family_reunion_cookoff` · family_chaos · Sharing a flat, income 22/day, rent 5/day

- A. Cook your signature dish (60%, roll +1)
- **B. Sabotage the competition (65%, roll +2)  ← chosen**
- C. Volunteer as judge (70%, roll +3)
- D. Order a takeaway (60%, roll +1, costs 10)

🎲 **15 +2 = 17** → **High success** (Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2)

> Nobody suspects a thing. You win by default and carry the shame quietly, but also the trophy, quite loudly.

**Effects:** Happiness +7, Money +5, Stress -5  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -3; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3  
**Now:** Happiness 79 (+5) · Health 100 · Fitness 47 · Intelligence 60 · Social 37 (-1) · Stress 39 (-4) · Money 291 (+18)

🏃 **Activities: A big night out** · 🎲 14 +1 = 15 → High success  
> A brilliant night. You dance, you laugh, you sing badly and loudly, and you get home happy and very tired.

**Effects:** Money -10, Social +7, Happiness +5, Stress -5

## Day 90 · Age 24 · The Body Double
`celeb_body_double` · celebrity_encounters · Sharing a flat, income 22/day, rent 5/day

- A. Do the helicopter stunt (50%, roll -1, hard, ☠️ deadly)
- **B. Do his chat show interview (70%, roll +3)  ← chosen**
- C. Attend his family birthday (80%, roll +5)
- D. Turn it down (65%, roll +2)

🎲 **15 +3 = 18** → **High success** (Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> You invent a plot involving a time-travelling submarine. The audience loves it so much the studio rewrites the actual film to match.

**Effects:** Money +10, Social +7  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4  
**Now:** Happiness 81 (-3) · Health 100 · Fitness 47 · Intelligence 60 · Social 50 (+6) · Stress 35 (+1) · Money 303 (+22)

🏆 **Seen It All**: Live through events from 26 different categories

## Day 91 · Age 24 · The Secret Gift Exchange
`season_festive_secret_gift` · seasonal · Sharing a flat, income 22/day, rent 5/day

- A. Hunt down the perfect gift (70%, roll +3, costs 10)
- B. Regift something from the cupboard (65%, roll +2)
- C. Make something by hand (70%, roll +3)
- **D. Swap names with your best friend (70%, roll +3)  ← chosen**

🎲 **9 +3 = 12** → **Mild success** (Online cult following +1, Second-hand car +1, In high spirits +1)

> your best friend swaps, but makes you promise to help wrap their presents. All of them. There are many.

**Effects:** Stress -3, Social +2  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3  
**Now:** Happiness 79 (-2) · Health 100 · Fitness 47 · Intelligence 60 · Social 51 (+1) · Stress 33 (-2) · Money 315 (+12)

🏃 **Activities: Pay for a gym session** · 🎲 9 +0 = 9 → Mild failure  
> You spend most of the session working out how the rowing machine turns on. It doesn't. You row in silence, on nothing.

**Effects:** Money -10, Happiness -2 · flags gym_regular

## Day 92 · Age 24 · The Parking Ticket Incident
`admin_parking_ticket_incident` · bureaucracy · Sharing a flat, income 22/day, rent 5/day

- A. Pay the fine and apologise (60%, roll +1, costs 25)
- B. Take it to the United Councils (65%, roll +2)
- **C. Declare your car independent (75%, roll +4)  ← chosen**
- D. Hide in the bakery (65%, roll +2)

🎲 **15 +4 = 19** → **High success** (Happiness, Social +1, Online cult following +1, Second-hand car +1, Cheerful +1)

> The Free Republic of Hatchbackia is recognised by two countries and a very enthusiastic seagull. As a sovereign nation, you are immune to parking fines forever.

**Effects:** Happiness +10, Social +7, Money +5  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4  
**Now:** Happiness 84 (+7) · Health 100 · Fitness 47 · Intelligence 60 · Social 57 (+6) · Stress 34 (+1) · Money 322 (+17)

🏃 **Activities: Quiet drinks with friends** · 🎲 18 +3 = 21 → High success  
> A lovely, easy evening with your favourite people. You feel properly caught up.

**Effects:** Social +5, Stress -5

## Day 93 · Age 24 · Something Went Ping
`fitness_gym_injury` · fitness · Sharing a flat, income 22/day, rent 5/day

- A. Rest it properly (75%, roll +4)
- B. Train through the pain (70%, roll +3)
- **C. See a physio (75%, roll +4, costs 15)  ← chosen**

🎲 **8 +4 = 12** → **Mild success** (Health +3, Spider powers +2, Very couch potato -2, In high spirits +1)

> The physio helps, though most sessions are spent hearing about their holiday in Malta. Your back is better; your knowledge of Malta, unmatched.

**Effects:** Money -15, Health +2 · flags -gym_regular  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4  
**Now:** Happiness 81 (-3) · Health 100 · Fitness 47 · Intelligence 60 · Social 61 (-1) · Stress 30 (+1) · Money 319 (-3)

## Day 94 · Age 24 · The Suspicious Inheritance
`family_suspicious_inheritance` · family_chaos · Sharing a flat, income 22/day, rent 5/day

- A. Accept everything (75%, roll +4)
- B. Ask for a death certificate (65%, roll +2)
- **C. Play the cursed accordion (60%, roll +1, hard)  ← chosen**
- D. Just make him a cup of tea (75%, roll +4)
- E. 🎲 Let fate decide

🎲 **8 +1 = 9** → **Mild failure** (Happiness, Social +1, Online cult following +1, Second-hand car +1, Cheerful +1, Cautious -1, In high spirits +1, Hard option -3)

> The curse is 'mild seagulls'. Only three come, but they follow you everywhere and join in with the chorus, badly.

**Effects:** Happiness -7, Social -5, Stress +3  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -1  
**Now:** Happiness 74 (-7) · Health 100 · Fitness 47 · Intelligence 60 · Social 55 (-6) · Stress 34 (+4) · Money 331 (+12)

🏃 **Activities: Quiet drinks with friends** · 🎲 1 +2 = 3 → Extreme failure  
> You lose the pub quiz to a team called "Quiz Team Aguilera" and take it far too personally. Words are said.

**Effects:** Social -5, Stress +5

## Day 95 · Age 24 · The Wrong Flight
`travel_wrong_flight` · travel_mishaps · Sharing a flat, income 22/day, rent 5/day

- A. Pretend you meant to come (65%, roll +2)
- B. Learn Flumpanian on the spot (60%, roll +1)
- C. Demand a flight home (60%, roll +1, costs 25)
- **D. Run for Grand Duke (75%, roll +4)  ← chosen**
- E. 🎲 Let fate decide

🎲 **11 +4 = 15** → **High success** (Social, Happiness +1, Online cult following +1, Second-hand car +1, Cheerful +1)

> You win by a landslide of 4 votes to 1. The 1 was the current Grand Duke, who is a swan. He takes it graciously.

**Effects:** Stress +5, Happiness +10, Social +7, Money +5  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Stress -1  
**Now:** Happiness 81 (+7) · Health 100 · Fitness 47 · Intelligence 60 · Social 56 (+6) · Stress 44 (+5) · Money 347 (+16)

🏃 **Activities: Pay for a gym session** · 🎲 7 +1 = 8 → Mild failure  
> You spend most of the session working out how the rowing machine turns on. It doesn't. You row in silence, on nothing.

**Effects:** Money -10, Happiness -2 · flags gym_regular

## Day 96 · Age 24 · The Body Double
`celeb_body_double` · celebrity_encounters · Sharing a flat, income 22/day, rent 5/day

🐦 *Omen: A bird pooed on your head (+1 to every roll)*

- A. Do the helicopter stunt (50%, roll -1, hard, ☠️ deadly)
- B. Do his chat show interview (75%, roll +4)
- C. Attend his family birthday (80%, roll +5)
- **D. Turn it down (60%, roll +1)  ← chosen**

🎲 **6 +1 = 7** → **Mild failure** (🐦 A bird pooed on your head +1)

> You make your dentist appointment, but the dentist only wants to talk about Rex Granitejaw's teeth.

**Effects:** Stress +3, Happiness -2  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -2, Stress -1  
**Now:** Happiness 76 (-3) · Health 100 · Fitness 47 · Intelligence 60 · Social 55 (-1) · Stress 47 (+3) · Money 348 (+11)

## Day 97 · Age 24 · The Parrot Will See You Now
`job_parrot_interview` · weird_jobs · Sharing a flat, income 22/day, rent 5/day

- A. Answer every question seriously (55%, roll +0)
- **B. Squawk back at him (75%, roll +4)  ← chosen**
- C. Bribe him with a cracker (65%, roll +2)
- D. Ask who's interviewing who (65%, roll +2)

🎲 **20 +4 = 24** → **Extreme success** (Social, Happiness +1, Online cult following +1, Second-hand car +1, Cheerful +1)

> Your squawk is so eloquent that Mr Pickles weeps. You're made Head of Bird Relations, with your own perch in the boardroom.

**Effects:** Money +15, Social +10, Happiness +10  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -1, Stress -1  
**Now:** Happiness 83 (+7) · Health 100 · Fitness 47 · Intelligence 60 · Social 63 (+8) · Stress 47 · Money 374 (+26)

## Day 98 · Age 24 · Locked In with a Stranger
`date_escape_room` · dating_disasters · Sharing a flat, income 22/day, rent 5/day

- A. Solve the puzzles together (75%, roll +4)
- B. Break down the door (75%, roll +4)
- C. Hold a romantic duck picnic (70%, roll +3)
- **D. Let Persimmon lead (75%, roll +4)  ← chosen**

🎲 **12 +4 = 16** → **High success** (Stress, Social +1, Online cult following +1, Second-hand car +1, In high spirits +1)

> Persimmon is a genius. They find a hidden lever in four minutes. You just stand there looking attractive and it works out brilliantly.

**Effects:** Stress -7, Social +5  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -1  
**Now:** Happiness 80 (-3) · Health 100 · Fitness 47 · Intelligence 60 · Social 66 (+3) · Stress 41 (-6) · Money 385 (+11)

🎂 *Birthday! Now 25. A new stage of life: Adult.*

🏃 **Activities: Study at the library** · 🎲 10 +2 = 12 → Mild success  
> You learn quite a lot, mostly about the man at the next table who reads with his lips moving.

**Effects:** Intelligence +2, Stress -1

## Day 99 · Age 25 · You Are Not Kaz Moonbeam
`celeb_mistaken_pop_star` · celebrity_encounters · Sharing a flat, income 22/day, rent 5/day

💇 *Omen: A great hair day (+1 to every roll)*

- A. Perform the show (80%, roll +5)
- **B. Mime and let backup do it (90%, roll +7, easy)  ← chosen**
- C. Tell the truth (80%, roll +5)
- D. Swap places with the real Kaz (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **13 +7 = 20** → **High success** (Stress +1, Cautious +1, In high spirits +1, 💇 A great hair day +1, Easy option +3)

> You flail rhythmically for two hours. Critics call it 'a bold new direction'. You're paid in a cheque with too many zeroes.

**Effects:** Money +11, Stress -3  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -6; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3, Social -1, Intelligence -1  
**Now:** Happiness 78 (-2) · Health 100 · Fitness 47 · Intelligence 61 (-1) · Social 64 (-2) · Stress 38 (-2) · Money 406 (+21)

## Day 100 · Age 25 · Chef Florian Scorch Needs You
`celeb_chef_kitchen` · celebrity_encounters · Sharing a flat, income 22/day, rent 5/day

- **A. Cook something incredible (60%, roll +1)  ← chosen**
- B. Free the lobster (70%, roll +3)
- C. Out-shout Florian (75%, roll +4)
- D. Find the toilet (60%, roll +1)

🎲 **7 +1 = 8** → **Mild failure** (Intelligence, Stress +1, Course certificate +1, Gaming PC +1, Very easily bored -2)

> Your toast is burnt on one side and frozen on the other. The judges are polite. Florian sighs into a tea towel.

**Effects:** Money -7, Happiness -3, Social -3  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -6; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -2, Intelligence -1  
**Now:** Happiness 74 (-4) · Health 100 · Fitness 47 · Intelligence 60 (-1) · Social 60 (-4) · Stress 39 (+1) · Money 409 (+3)

## Day 101 · Age 25 · Snowed In (Literally)
`season_festive_snow_globe` · seasonal · Sharing a flat, income 22/day, rent 5/day

- A. Shake your way out (70%, roll +3)
- B. Befriend the tiny snowman (70%, roll +3)
- C. Wave for help (70%, roll +3)
- **D. Enjoy the snow globe life (65%, roll +2)  ← chosen**

🎲 **11 +2 = 13** → **Mild success** (Stress, Happiness +1, Cheerful +1)

> It's peaceful in there, though the snow gets everywhere. You leave relaxed, but you're finding glitter in your ears until January.

**Effects:** Stress -5, Happiness +2  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -6; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -2  
**Now:** Happiness 75 (+1) · Health 100 · Fitness 47 · Intelligence 60 · Social 59 (-1) · Stress 35 (-4) · Money 419 (+10)

## Day 102 · Age 25 · The Great Reunion Cook-Off
`family_reunion_cookoff` · family_chaos · Sharing a flat, income 22/day, rent 5/day

- A. Cook your signature dish (60%, roll +1)
- **B. Sabotage the competition (70%, roll +3)  ← chosen**
- C. Volunteer as judge (75%, roll +4)
- D. Order a takeaway (65%, roll +2, costs 15)

🎲 **13 +3 = 16** → **High success** (Intelligence, Social +1, Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2)

> Nobody suspects a thing. You win by default and carry the shame quietly, but also the trophy, quite loudly.

**Effects:** Happiness +7, Money +8, Stress -5  
**Daily life:** Wages Money +22; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -6; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3  
**Now:** Happiness 80 (+5) · Health 100 · Fitness 47 · Intelligence 60 · Social 58 (-1) · Stress 31 (-4) · Money 437 (+18)

## Day 103 · Age 25 · The Big Promotion
`work_promotion` · work · Sharing a flat, income 22/day, rent 5/day

- A. Present a brilliant plan (65%, roll +2)
- **B. Out-schmooze Derek (75%, roll +4)  ← chosen**
- C. Let Derek have it (65%, roll +2)
- D. Threaten to quit (75%, roll +4)

🎲 **10 +4 = 14** → **Mild success** (Social +1, Online cult following +1, Second-hand car +1, In high spirits +1)

> You get the job, but you had to let the director win at golf eleven times. Your swing will never recover.

**Effects:** Stress +5, Social +3 · sets income = 26  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -7; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3  
**Now:** Happiness 78 (-2) · Health 100 · Fitness 47 · Intelligence 60 · Social 60 (+2) · Stress 37 (+6) · Money 451 (+14)
**Life change:** Sharing a flat, income 26/day, rent 5/day

🏆 **Corner Office**: Earn 25 a day

🏃 **Activities: Quiet drinks with friends** · 🎲 9 +3 = 12 → Mild success  
> A nice evening, though one friend spent an hour talking about their new air fryer. You know a lot about air fryers now.

**Effects:** Social +2, Stress -2

## Day 104 · Age 25 · The Glowing Mushroom
`food_mystery_mushroom` · food_disasters · Sharing a flat, income 26/day, rent 5/day

- **A. Eat the whole thing (70%, roll +3)  ← chosen**
- B. Just give it a little lick (90%, roll +7, easy)
- C. Sell it to a fancy restaurant (70%, roll +3)
- D. Put it back and walk away (60%, roll +1)

🎲 **7 +3 = 10** → **Mild success** (Health +3, Spider powers +2, Very couch potato -2)

> You feel slightly cleverer and slightly purple. Half the glow, half the genius.

**Effects:** Intelligence +3, Happiness +2  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -7; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3, Intelligence -1  
**Now:** Happiness 78 · Health 100 · Fitness 47 · Intelligence 62 (+2) · Social 61 (-1) · Stress 36 (+1) · Money 465 (+14)

🛒 **The shop: Buy a garden hot tub** · 🎲 16 +1 = 17 → High success  
> The hot tub arrives on time, fills perfectly and bubbles like a happy soup. You sit in it in the rain, feeling smug.

**Effects:** Money -75, Stress -7 · flags item_hot_tub

## Day 105 · Age 25 · The Sneeze Heard Round the World
`net_viral_sneeze` · internet_fame · Sharing a flat, income 26/day, rent 5/day

- A. Become the Sneeze Person (55%, roll +0, hard)
- B. Sign with the cereal company (60%, roll +1)
- **C. Delete everything and hide (60%, roll +1)  ← chosen**
- D. Claim the fan did it (70%, roll +3)

🎲 **7 +1 = 8** → **Mild failure** (Stress +1)

> You delete everything, but your nan has already reposted it. Your nan has 400 followers, and all of them are sharing it.

**Effects:** Stress +3, Happiness -2  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -6; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -2, Intelligence -1  
**Now:** Happiness 75 (-3) · Health 100 · Fitness 47 · Intelligence 61 (-1) · Social 60 (-1) · Stress 32 (+3) · Money 404 (+14)

🎂 *Birthday! Now 26.*

## Day 106 · Age 26 · Blind Date with a Badger
`date_mascot_blind_date` · dating_disasters · Sharing a flat, income 26/day, rent 5/day

- **A. Go along with it (75%, roll +4)  ← chosen**
- B. Demand to see their face (60%, roll +1)
- C. Show up as a mascot too (75%, roll +4)
- D. Take Kevin to a fancy dinner (70%, roll +3, costs 22)

🎲 **1 +4 = 5** → **Extreme failure** (Happiness, Social +1, Online cult following +1, Second-hand car +1, Cheerful +1)

> Kevin's costume snags on the coat stand and drags half the restaurant into a conga line. You're banned. Kevin isn't.

**Effects:** Happiness -10, Social -7, Money -8  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -6; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Intelligence -1  
**Now:** Happiness 66 (-9) · Health 100 · Fitness 47 · Intelligence 60 (-1) · Social 52 (-8) · Stress 32 · Money 410 (+6)

🌱 *🌧️ In a slump: 2 failures in a row. -1 to every roll until something works.*

🏆 **Hopeless Romantic**: Go on three disastrous dates

## Day 107 · Age 26 · The Hedge War
`neighbour_hedge_war` · neighbours · Sharing a flat, income 26/day, rent 5/day

- A. Retaliate with topiary (60%, roll +1)
- B. Invite Clive round for tea (60%, roll +1)
- **C. Escalate to the residents' committee (60%, roll +1)  ← chosen**
- D. Lean into it (60%, roll +1)

🎲 **5 +1 = 6** → **Mild failure** (Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2, In a slump (2 in a row) -1)

> The committee adjourns to consider the matter. Eight months later it is still considering it, and the hedge has grown a moustache.

**Effects:** Stress +3, Happiness -3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -6; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1  
**Now:** Happiness 64 (-2) · Health 100 · Fitness 47 · Intelligence 60 · Social 51 (-1) · Stress 35 (+3) · Money 424 (+14)

## Day 108 · Age 26 · Officially Deceased
`admin_legally_dead` · bureaucracy · Sharing a flat, income 26/day, rent 5/day

- **A. Fill out Form D-47 (Undeath) (55%, roll +0, costs 8)  ← chosen**
- B. Attend your own funeral (60%, roll +1)
- C. Haunt the clerk (65%, roll +2)
- D. Enjoy being dead (55%, roll +0)

🎲 **17 +0 = 17** → **High success** (Intelligence, Stress +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In a slump (3 in a row) -1)

> After 63 pages, two stamps and a witness statement from your dentist, you are declared alive again. The clerk even says 'welcome back'.

**Effects:** Money -8, Intelligence +5, Stress -7  
**Daily life:** Wages Money +26; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -6; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Intelligence -1  
**Now:** Happiness 65 (+1) · Health 100 · Fitness 47 · Intelligence 64 (+4) · Social 50 (-1) · Stress 28 (-7) · Money 434 (+10)

🌱 *The slump is over.*

🛒 **The shop: Fit a fancy kitchen** · 🎲 4 +1 = 5 → High failure  
> The kitchen arrives in the wrong colour: a bright, insistent mustard. It's yours. Every meal now looks slightly jaundiced.

**Effects:** Money -75, Happiness -5 · flags item_kitchen

## Day 109 · Age 26 · The Great Reunion Cook-Off
`family_reunion_cookoff` · family_chaos · Sharing a flat, income 26/day, rent 5/day

- A. Cook your signature dish (60%, roll +1)
- B. Sabotage the competition (65%, roll +2)
- C. Volunteer as judge (75%, roll +4)
- **D. Order a takeaway (65%, roll +2, costs 15)  ← chosen**

🎲 **5 +2 = 7** → **Mild failure** (Money, Stress +2)

> Uncle Derek finds a Burger Baron napkin in your apron pocket. Nobody says anything, but the judges quietly mark you down to last.

**Effects:** Money -15, Stress +3, Happiness -3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Intelligence -1  
**Now:** Happiness 58 (-2) · Health 100 · Fitness 47 · Intelligence 63 (-1) · Social 49 (-1) · Stress 31 (+3) · Money 359

## Day 110 · Age 26 · Love in Aisle Five
`rel_love_in_aisle_five` · relationships · Sharing a flat, income 26/day, rent 5/day

- A. Offer to share it (65%, roll +2)
- B. Challenge them to a duel (55%, roll +0, hard)
- C. Write a poem on the receipt (60%, roll +1)
- **D. Let them have it (80%, roll +5, easy)  ← chosen**

🎲 **11 +5 = 16** → **High success** (Stress +1, Cautious +1, Easy option +3)

> They call after you and give you half anyway. You don't swap numbers, but you think about it for weeks.

**Effects:** Stress -3, Happiness +2  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Intelligence -1  
**Now:** Happiness 61 (+3) · Health 100 · Fitness 47 · Intelligence 62 (-1) · Social 48 (-1) · Stress 28 (-3) · Money 374 (+15)

## Day 111 · Age 26 · Something Went Ping
`fitness_gym_injury` · fitness · Sharing a flat, income 26/day, rent 5/day

🧂 *Omen: Somebody spilled the salt (-1 to every roll)*

- **A. Rest it properly (65%, roll +2)  ← chosen**
- B. Train through the pain (60%, roll +1)
- C. See a physio (65%, roll +2, costs 22)

🎲 **19 +2 = 21** → **High success** (Health +3, Spider powers +2, Very couch potato -2, 🧂 Somebody spilled the salt -1)

> A few quiet days on the sofa and the ping fades. Your back forgives you, mostly.

**Effects:** Health -5, Fitness -5, Stress -5 · flags -gym_regular  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Intelligence -1  
**Now:** Happiness 62 (+1) · Health 97 (-3) · Fitness 42 (-5) · Intelligence 61 (-1) · Social 47 (-1) · Stress 23 (-5) · Money 389 (+15)

## Day 112 · Age 26 · The Very Nice Neighbour
`neighbour_too_friendly` · neighbours · Sharing a flat, income 26/day, rent 5/day

- **A. Confront him directly (65%, roll +2)  ← chosen**
- B. Out-nice him (75%, roll +4)
- C. Investigate at night (65%, roll +2)
- D. Just enjoy the casseroles (65%, roll +2)

🎲 **12 +2 = 14** → **Mild success** (Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2)

> The coat whispers 'two and a half', which raises more questions than it answers. The casseroles continue, slightly smaller.

**Effects:** Happiness +3, Health +3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -6; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Intelligence -1  
**Now:** Happiness 66 (+4) · Health 100 (+3) · Fitness 42 · Intelligence 60 (-1) · Social 46 (-1) · Stress 23 · Money 403 (+14)

🎂 *Birthday! Now 27.*

## Day 113 · Age 27 · A Lifetime Supply of Spoons
`money_lifetime_supply` · money_madness · Sharing a flat, income 26/day, rent 5/day

- **A. Sell them online (65%, roll +2)  ← chosen**
- B. Build a spoon fortress (65%, roll +2)
- C. Become a spoon musician (75%, roll +4)
- D. Demand they take them back (70%, roll +3)

🎲 **9 +2 = 11** → **Mild success** (Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2)

> A craft shop buys 300 spoons to make wind chimes. Profitable, but the other 79,700 are still on your lawn.

**Effects:** Money +7, Happiness +2  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -6; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1  
**Now:** Happiness 69 (+3) · Health 100 · Fitness 42 · Intelligence 60 · Social 45 (-1) · Stress 23 · Money 424 (+21)

## Day 114 · Age 27 · The Volcano Wing Challenge
`food_chilli_contest` · food_disasters · Sharing a flat, income 26/day, rent 5/day

- A. Eat all twelve wings (50%, roll -1, hard, ☠️ deadly)
- **B. Smuggle in a pint of milk (60%, roll +1)  ← chosen**
- C. Bribe the chef (70%, roll +3, costs 15)
- D. Become the commentator (75%, roll +4)

🎲 **5 +1 = 6** → **Mild failure** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2)

> You run out of milk on wing four and the heat catches up with you. You retire early, sweating, with the empty carton still up your sleeve.

**Effects:** Social -3, Happiness -3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -6; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1  
**Now:** Happiness 67 (-2) · Health 100 · Fitness 42 · Intelligence 60 · Social 41 (-4) · Stress 23 · Money 438 (+14)

## Day 115 · Age 27 · The Body Double
`celeb_body_double` · celebrity_encounters · Sharing a flat, income 26/day, rent 5/day

- A. Do the helicopter stunt (50%, roll -1, hard, ☠️ deadly)
- B. Do his chat show interview (65%, roll +2)
- C. Attend his family birthday (75%, roll +4)
- **D. Turn it down (65%, roll +2)  ← chosen**

🎲 **3 +2 = 5** → **High failure** (Stress +2)

> They hire a mannequin instead. The mannequin gets an award. You watch it from your sofa.

**Effects:** Stress +5, Happiness -3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -7; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1  
**Now:** Happiness 65 (-2) · Health 100 · Fitness 42 · Intelligence 60 · Social 40 (-1) · Stress 28 (+5) · Money 451 (+13)

🌱 *🌧️ In a slump: 2 failures in a row. -1 to every roll until something works.*

## Day 116 · Age 27 · Locked In with a Stranger
`date_escape_room` · dating_disasters · Sharing a flat, income 26/day, rent 5/day

🥠 *Omen: An ominous fortune cookie (-1 to every roll)*

- A. Solve the puzzles together (55%, roll +0)
- B. Break down the door (60%, roll +1)
- **C. Hold a romantic duck picnic (60%, roll +1)  ← chosen**
- D. Let Persimmon lead (55%, roll +0)

🎲 **2 +1 = 3** → **High failure** (Happiness, Stress +1, Fancy kitchen +1, Cheerful +1, In a slump (2 in a row) -1, 🥠 An ominous fortune cookie -1)

> The ducks keep coming. Your picnic is buried. Persimmon has to dig you out using the laminated plan as a shovel.

**Effects:** Happiness -7, Stress +5  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -7; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1  
**Now:** Happiness 59 (-6) · Health 100 · Fitness 42 · Intelligence 60 · Social 39 (-1) · Stress 33 (+5) · Money 464 (+13)

🛒 **The shop: Join the gym** · 🎲 13 +2 = 15 → High success  
> You join the gym and actually go. Twice a week! The receptionist knows your name and says it with respect.

**Effects:** Money -15, Health +5 · flags item_gym

## Day 117 · Age 27 · Your Future Is Now (Your Job)
`job_fortune_cookie_writer` · weird_jobs · Sharing a flat, income 26/day, rent 5/day

🥠 *Omen: An ominous fortune cookie (-1 to every roll)*

- A. Write genuinely wise fortunes (50%, roll -1)
- B. Make the fortunes oddly specific (60%, roll +1)
- C. Copy-paste 'Help, I'm trapped' (50%, roll -1)
- **D. Hide a treasure map in them (55%, roll +0)  ← chosen**

🎲 **1 +0 = 1** → **Extreme failure** (Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2, In a slump (3 in a row) -1, 🥠 An ominous fortune cookie -1)

> The map leads everyone to the factory, where they dig up the floor until the cookie line falls into the basement. Somehow, it's your face on the 'wanted' poster.

**Effects:** Social -10, Happiness -7  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -7; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Social +2  
**Now:** Happiness 53 (-6) · Health 100 · Fitness 42 · Intelligence 60 · Social 30 (-9) · Stress 33 · Money 461 (+12)

🏃 **Activities: Train with your membership** · 🎲 3 -2 = 1 → High failure  
> You pull on the wrong muscle trying to look casual near the squat rack. You leave walking like a crab.

**Effects:** Happiness -5 · flags gym_regular

## Day 118 · Age 27 · The Volcano Wing Challenge
`food_chilli_contest` · food_disasters · Sharing a flat, income 26/day, rent 5/day

- A. Eat all twelve wings (45%, roll -2, hard, ☠️ deadly)
- B. Smuggle in a pint of milk (55%, roll +0)
- **C. Bribe the chef (60%, roll +1, costs 15)  ← chosen**
- D. Become the commentator (65%, roll +2)

🎲 **2 +1 = 3** → **High failure** (Online cult following +1, Second-hand car +1, In a slump (4 in a row) -1)

> The chef pockets your money and gives you a double dose. You set off the smoke alarm just by breathing out.

**Effects:** Money -15, Social -5, Stress +5  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -7; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Social +3  
**Now:** Happiness 49 (+1) · Health 100 · Fitness 42 · Intelligence 60 · Social 27 (-3) · Stress 38 (+5) · Money 458 (-3)

## Day 119 · Age 27 · The New Neighbour
`friend_new_neighbour` · friends · Sharing a flat, income 26/day, rent 5/day

🪞 *Omen: A mirror broke this morning (-2 to every roll)*

- **A. Bring round a welcome cake (40%, roll -3, costs 8)  ← chosen**
- B. Ask about the canoe (50%, roll -1)
- C. Help them unpack (40%, roll -3, hard)
- D. Keep yourself to yourself (65%, roll +2, easy)
- E. 🎲 Let fate decide

🎲 **10 -3 = 7** → **Mild failure** (Social -2, Online cult following +1, Second-hand car +1, In a slump (5 in a row) -1, 🪞 A mirror broke this morning -2)

> They're mildly allergic to the icing. They sneeze politely through the whole visit, and you leave before the kettle boils.

**Effects:** Money -8, Social -3, Happiness -3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -7; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Lonely Happiness -1; Everyday life Social +3  
**Now:** Happiness 46 (-3) · Health 100 · Fitness 42 · Intelligence 60 · Social 26 (-1) · Stress 38 · Money 462 (+4)

🎂 *Birthday! Now 28.*

## Day 120 · Age 28 · The Great Reunion Cook-Off
`family_reunion_cookoff` · family_chaos · Sharing a flat, income 26/day, rent 5/day

🍀 *Omen: A four-leaf clover (+2 to every roll)*

- A. Cook your signature dish (65%, roll +2)
- B. Sabotage the competition (70%, roll +3)
- **C. Volunteer as judge (80%, roll +5)  ← chosen**
- D. Order a takeaway (65%, roll +2, costs 15)

🎲 **17 +5 = 22** → **High success** (Health, Social +1, Online cult following +1, Second-hand car +1, Gym membership +1, Spider powers +2, Very couch potato -2, In a slump (6 in a row) -1, 🍀 A four-leaf clover +2)

> You eat 37 dishes, give everyone a diplomatic 'joint first place' and are hailed as the family's wisest member. Nobody remembers who won.

**Effects:** Social +10, Happiness +7, Health +3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -7; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1  
**Now:** Happiness 54 (+8) · Health 100 · Fitness 42 · Intelligence 60 · Social 35 (+9) · Stress 38 · Money 474 (+12)

🌱 *The slump is over.*

## Day 121 · Age 28 · Locked In with a Stranger
`date_escape_room` · dating_disasters · Sharing a flat, income 26/day, rent 5/day

- A. Solve the puzzles together (65%, roll +2)
- B. Break down the door (75%, roll +4)
- C. Hold a romantic duck picnic (70%, roll +3)
- **D. Let Persimmon lead (65%, roll +2)  ← chosen**
- E. 🎲 Let fate decide

🎲 **17 +2 = 19** → **High success** (Online cult following +1, Second-hand car +1)

> Persimmon is a genius. They find a hidden lever in four minutes. You just stand there looking attractive and it works out brilliantly.

**Effects:** Stress -7, Social +5  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -7; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1  
**Now:** Happiness 55 (+1) · Health 100 · Fitness 42 · Intelligence 60 · Social 39 (+4) · Stress 31 (-7) · Money 486 (+12)

## Day 122 · Age 28 · Snowed In (Literally)
`season_festive_snow_globe` · seasonal · Sharing a flat, income 26/day, rent 5/day

- **A. Shake your way out (75%, roll +4)  ← chosen**
- B. Befriend the tiny snowman (60%, roll +1)
- C. Wave for help (65%, roll +2)
- D. Enjoy the snow globe life (70%, roll +3)

🎲 **10 +4 = 14** → **Mild success** (Health +3, Gym membership +1, Spider powers +2, Very couch potato -2)

> You get out, but you're still covered in fake snow. For the rest of December you leave a trail of glitter wherever you go.

**Effects:** Happiness +3, Health +2  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -8; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1  
**Now:** Happiness 59 (+4) · Health 100 · Fitness 42 · Intelligence 60 · Social 38 (-1) · Stress 31 · Money 497 (+11)

## Day 123 · Age 28 · The Glowing Mushroom
`food_mystery_mushroom` · food_disasters · Sharing a flat, income 26/day, rent 5/day

- A. Eat the whole thing (75%, roll +4)
- B. Just give it a little lick (95%, roll +8, easy)
- C. Sell it to a fancy restaurant (60%, roll +1)
- **D. Put it back and walk away (60%, roll +1)  ← chosen**

🎲 **12 +1 = 13** → **Mild success** (Stress +1)

> You walk away, mostly calm, though you glance back twice. It's still humming.

**Effects:** Stress -2  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -8; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1  
**Now:** Happiness 60 (+1) · Health 100 · Fitness 42 · Intelligence 60 · Social 37 (-1) · Stress 29 (-2) · Money 508 (+11)

## Day 124 · Age 28 · The Cursed Car Boot Bargain
`super_car_boot_curse` · supernatural · Sharing a flat, income 26/day, rent 5/day

💇 *Omen: A great hair day (+1 to every roll)*

- A. Sell it at the next car boot (75%, roll +4)
- B. Hire an exorcist (70%, roll +3, costs 22)
- **C. Befriend the clown (80%, roll +5)  ← chosen**
- D. Read the small print (65%, roll +2)

🎲 **14 +5 = 19** → **High success** (Online cult following +1, Second-hand car +1, Fancy kitchen +1, Cheerful +1, 💇 A great hair day +1)

> You name it Mr Biscuits and start leaving it a cup of tea. In return it scares off burglars and occasionally finds your lost keys. Best 50p you ever spent.

**Effects:** Happiness +10, Social +5  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -8; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -1  
**Now:** Happiness 70 (+10) · Health 100 · Fitness 42 · Intelligence 60 · Social 41 (+4) · Stress 29 · Money 519 (+11)

## Day 125 · Age 28 · The Great Cheese Chase
`sport_cheese_chase` · sports_and_competitions · Sharing a flat, income 26/day, rent 5/day

- A. Sprint after the cheese (55%, roll +0, hard, ☠️ deadly)
- B. Roll down like a log (70%, roll +3)
- C. Bring a snowboard (70%, roll +3)
- **D. Run the cheese betting stall (80%, roll +5, easy)  ← chosen**

🎲 **1 +5 = 6** → **Extreme failure** (Money, Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, Cautious +1, Easy option +3)

> The cheese rolls into your cash box and the crowd chasing it rolls over you. You lose the money, the stall and both shoes.

**Effects:** Money -11, Stress +3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -8; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -1  
**Now:** Happiness 70 · Health 100 · Fitness 42 · Intelligence 60 · Social 40 (-1) · Stress 32 (+3) · Money 519

## Day 126 · Age 28 · The Volcano Wing Challenge
`food_chilli_contest` · food_disasters · Sharing a flat, income 26/day, rent 5/day

- A. Eat all twelve wings (50%, roll -1, hard, ☠️ deadly)
- B. Smuggle in a pint of milk (60%, roll +1)
- **C. Bribe the chef (70%, roll +3, costs 15)  ← chosen**
- D. Become the commentator (75%, roll +4)

🎲 **19 +3 = 22** → **High success** (Money, Social +1, Online cult following +1, Second-hand car +1)

> The chef swaps your wings for barbecue ones. You win easily and feel only slightly guilty.

**Effects:** Money -15, Social +7, Stress -7  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -8; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -1  
**Now:** Happiness 70 · Health 100 · Fitness 42 · Intelligence 60 · Social 46 (+6) · Stress 25 (-7) · Money 515 (-4)

🎂 *Birthday! Now 29.*

## Day 127 · Age 29 · Your Future Is Now (Your Job)
`job_fortune_cookie_writer` · weird_jobs · Sharing a flat, income 26/day, rent 5/day

- A. Write genuinely wise fortunes (60%, roll +1)
- B. Make the fortunes oddly specific (70%, roll +3)
- C. Copy-paste 'Help, I'm trapped' (65%, roll +2)
- **D. Hide a treasure map in them (65%, roll +2)  ← chosen**

🎲 **3 +2 = 5** → **High failure** (Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2)

> You accidentally draw the map to your own house. Hundreds of people dig up your garden. One of them finds your neighbour's lost tortoise, so at least that's good.

**Effects:** Social -7, Happiness -5  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -8; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1  
**Now:** Happiness 66 (-4) · Health 100 · Fitness 42 · Intelligence 60 · Social 38 (-8) · Stress 25 · Money 526 (+11)

🏃 **Activities: A big night out** · 🎲 16 +1 = 17 → High success  
> A brilliant night. You dance, you laugh, you sing badly and loudly, and you get home happy and very tired.

**Effects:** Money -15, Social +7, Happiness +5, Stress -5

## Day 128 · Age 29 · Too Rich to Function
`money_buy_volcano` · money_madness · Sharing a flat, income 26/day, rent 5/day

- A. Buy the volcano (40%, roll -3, hard, costs 200, ☠️ deadly)
- B. Solid-gold hamster wheel (70%, roll +3, costs 120)
- **C. The face-shaped island (70%, roll +3, costs 250)  ← chosen**
- D. Give it all to a pigeon charity (70%, roll +3, costs 100)
- E. 🎲 Let fate decide

🎲 **8 +3 = 11** → **Mild success** (Money, Social +1, Online cult following +1, Second-hand car +1)

> The island is a perfect likeness, except one ear that is slowly sinking. Tourists still visit, mostly to watch it go.

**Effects:** Money -250, Happiness +5, Social +3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -3; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -2  
**Now:** Happiness 75 (+4) · Health 100 · Fitness 42 · Intelligence 60 · Social 47 (+2) · Stress 20 · Money 277 (-234)

## Day 129 · Age 29 · The Parrot Will See You Now
`job_parrot_interview` · weird_jobs · Sharing a flat, income 26/day, rent 5/day

🐈‍⬛ *Omen: A black cat crossed the path (-1 to every roll)*

- A. Answer every question seriously (55%, roll +0)
- B. Squawk back at him (75%, roll +4)
- **C. Bribe him with a cracker (55%, roll +0)  ← chosen**
- D. Ask who's interviewing who (60%, roll +1)

🎲 **13 +0 = 13** → **Mild success** (Money +1, 🐈‍⬛ A black cat crossed the path -1)

> Mr Pickles takes the cracker and hires you, but now expects one every morning, warmed, on a tiny plate.

**Effects:** Money +7, Stress -2  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -2  
**Now:** Happiness 74 (-1) · Health 100 · Fitness 42 · Intelligence 60 · Social 46 (-1) · Stress 18 (-2) · Money 299 (+22)

## Day 130 · Age 29 · SandwichCon
`net_sandwich_convention` · internet_fame · Sharing a flat, income 26/day, rent 5/day

- **A. Give the keynote (70%, roll +3)  ← chosen**
- B. Run the merch stand (60%, roll +1)
- C. Hide inside the statue (75%, roll +4)
- D. 🎲 Let fate decide
- ~~Announce a new prophecy~~ (locked: social 46 < 50)

🎲 **5 +3 = 8** → **Mild failure** (Social, Stress +1, Online cult following +1, Second-hand car +1)

> You lose your notes and speak from memory. It's mostly about your bus journey here. They clap politely and check their watches.

**Effects:** Stress +5, Social -5, Happiness -5  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -1  
**Now:** Happiness 69 (-5) · Health 100 · Fitness 42 · Intelligence 60 · Social 40 (-6) · Stress 23 (+5) · Money 314 (+15)

🏃 **Activities: Sign up for an evening course** · 🎲 6 +1 = 7 → Mild failure  
> You turn up to the wrong room and spend an evening in Advanced Bellringing. Too embarrassed to go back, you quietly drop out.

**Effects:** Money -22, Stress +5, Happiness -2

## Day 131 · Age 29 · The Great Cheese Chase
`sport_cheese_chase` · sports_and_competitions · Sharing a flat, income 26/day, rent 5/day

- A. Sprint after the cheese (55%, roll +0, hard, ☠️ deadly)
- B. Roll down like a log (70%, roll +3)
- C. Bring a snowboard (70%, roll +3)
- **D. Run the cheese betting stall (80%, roll +5, easy)  ← chosen**
- E. 🎲 Let fate decide

🎲 **20 +5 = 25** → **Extreme success** (Money, Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, Cautious +1, Easy option +3)

> The council asks you to run the book every year. You go home with a bulging cash box and a free wheel of cheese.

**Effects:** Money +16, Stress -5  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1  
**Now:** Happiness 68 (+1) · Health 100 · Fitness 42 · Intelligence 60 · Social 39 (-1) · Stress 23 (-5) · Money 323 (+31)

## Day 132 · Age 29 · The Suspicious Inheritance
`family_suspicious_inheritance` · family_chaos · Sharing a flat, income 26/day, rent 5/day

🪐 *Omen: Mercury is in retrograde (-1 to every roll)*

- **A. Accept everything (70%, roll +3)  ← chosen**
- B. Ask for a death certificate (55%, roll +0)
- C. Play the cursed accordion (50%, roll -1, hard)
- D. Just make him a cup of tea (55%, roll +0)
- E. 🎲 Let fate decide

🎲 **7 +3 = 10** → **Mild success** (Happiness, Stress +2, Fancy kitchen +1, Cheerful +1, 🪐 Mercury is in retrograde -1)

> The lighthouse is lovely, but the lamp only works if you sing to it. You do, every night. The passing ships seem to appreciate it.

**Effects:** Money +7, Happiness +3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -1  
**Now:** Happiness 71 (+3) · Health 100 · Fitness 42 · Intelligence 60 · Social 38 (-1) · Stress 23 · Money 344 (+21)

## Day 133 · Age 29 · You Are Not Kaz Moonbeam
`celeb_mistaken_pop_star` · celebrity_encounters · Sharing a flat, income 26/day, rent 5/day

- **A. Perform the show (75%, roll +4)  ← chosen**
- B. Mime and let backup do it (85%, roll +6, easy)
- C. Tell the truth (65%, roll +2)
- ~~Swap places with the real Kaz~~ (locked: social 38 < 55)

🎲 **7 +4 = 11** → **Mild success** (Online cult following +1, Second-hand car +1, Fancy kitchen +1, Cheerful +1)

> The crowd loves your song, but you only know one, so you sing it eleven times. By the end they know all the words.

**Effects:** Stress +7, Happiness +5, Social +5, Money +4  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -2  
**Now:** Happiness 75 (+4) · Health 100 · Fitness 42 · Intelligence 60 · Social 42 (+4) · Stress 30 (+7) · Money 362 (+18)

🎂 *Birthday! Now 30.*

## Day 134 · Age 30 · Officially Deceased
`admin_legally_dead` · bureaucracy · Sharing a flat, income 26/day, rent 5/day

- A. Fill out Form D-47 (Undeath) (60%, roll +1, costs 8)
- B. Attend your own funeral (60%, roll +1)
- **C. Haunt the clerk (80%, roll +5)  ← chosen**
- D. Enjoy being dead (60%, roll +1)

🎲 **16 +5 = 21** → **High success** (Happiness, Health +2, Gym membership +1, Fancy kitchen +1, Spider powers +2, Cheerful +1, Very couch potato -2)

> After three days of rattling chains outside his window, the clerk restores your status and begs you to 'go into the light'. You go into the light. It's the café across the road.

**Effects:** Happiness +10, Stress -5  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4  
**Now:** Happiness 82 (+7) · Health 100 · Fitness 42 · Intelligence 60 · Social 41 (-1) · Stress 25 (-5) · Money 376 (+14)

## Day 135 · Age 30 · The Cat Has Opinions
`pet_genius_cat` · pets_and_animals · Sharing a flat, income 26/day, rent 5/day

- A. Ask it for life advice (65%, roll +2)
- **B. Put it to work (75%, roll +4)  ← chosen**
- C. Reassert dominance (80%, roll +5)
- D. Enrol yourself in its classes (65%, roll +2)

🎲 **14 +4 = 18** → **High success** (Social, Money +1, Online cult following +1, Second-hand car +1, In high spirits +1)

> You set the cat up as a freelance accountant. Clients love it. It insists on being paid in tuna, and frankly so do you.

**Effects:** Money +15, Social +5  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -6; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3  
**Now:** Happiness 80 (-2) · Health 100 · Fitness 42 · Intelligence 60 · Social 45 (+4) · Stress 25 · Money 404 (+28)

## Day 136 · Age 30 · The Great Reunion Cook-Off
`family_reunion_cookoff` · family_chaos · Sharing a flat, income 26/day, rent 5/day

🧂 *Omen: Somebody spilled the salt (-1 to every roll)*

- A. Cook your signature dish (60%, roll +1)
- B. Sabotage the competition (65%, roll +2)
- C. Volunteer as judge (80%, roll +5)
- **D. Order a takeaway (65%, roll +2, costs 15)  ← chosen**

🎲 **3 +2 = 5** → **High failure** (Money, Stress +2, In high spirits +1, 🧂 Somebody spilled the salt -1)

> The delivery driver shouts 'BURGER BARON ORDER FOR YOU!' across the garden mid-judging. Grandad turns off the blowtorch in disgust.

**Effects:** Money -15, Stress +5, Happiness -5  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -6; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -2  
**Now:** Happiness 74 (-6) · Health 100 · Fitness 42 · Intelligence 60 · Social 44 (-1) · Stress 30 (+5) · Money 402 (-2)

🏃 **Activities: Study at the library** · 🎲 1 +1 = 2 → Extreme failure  
> You knock over an entire bookshelf, which knocks over the next one. The librarian's silence is the loudest thing you've ever heard.

**Effects:** Intelligence -5, Stress +3

## Day 137 · Age 30 · Mistaken for a Pro
`sport_mistaken_athlete` · sports_and_competitions · Sharing a flat, income 26/day, rent 5/day

- A. Play like your life depends on it (60%, roll +1, hard)
- B. Become the goalkeeper (70%, roll +3)
- C. Fake an injury immediately (65%, roll +2)
- **D. Sign the contract quickly (60%, roll +1)  ← chosen**

🎲 **17 +1 = 18** → **High success** (Money, Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2)

> You sign a three-year deal and immediately retire 'due to a sore toe'. The money is excellent. Nobody ever finds out.

**Effects:** Money +22, Stress -5  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -6; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -1  
**Now:** Happiness 74 · Health 100 · Fitness 42 · Intelligence 55 · Social 43 (-1) · Stress 28 (-5) · Money 437 (+35)

## Day 138 · Age 30 · The Lottery Ticket
`money_lottery_ticket` · money_madness · Sharing a flat, income 26/day, rent 5/day

- A. Buy a lottery ticket (75%, roll +4, costs 8)
- B. Buy a scratchcard instead (75%, roll +4, costs 8)
- C. Hand the found ticket to the stranger (65%, roll +2)
- **D. Walk past and keep your money (60%, roll +1)  ← chosen**

🎲 **2 +1 = 3** → **High failure** (Stress +1)

> Your neighbour wins a modest prize and won't stop talking about it over the fence. You smile through gritted teeth.

**Effects:** Stress +3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -7; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -1  
**Now:** Happiness 74 · Health 100 · Fitness 42 · Intelligence 55 · Social 42 (-1) · Stress 31 (+3) · Money 449 (+12)

🏃 **Activities: Train with your membership** · 🎲 1 -1 = 0 → Extreme failure  
> Your membership card won't scan, the turnstile traps you and the whole reception watches a staff member free you with a spoon.

**Effects:** Happiness -7 · flags gym_regular

## Day 139 · Age 30 · Trouble in the Alley
`spider_hero` · mutant_spider · Sharing a flat, income 26/day, rent 5/day

💥 *Omen: Every mirror in town broke at once (-4 to every roll)*

- A. Step in (55%, roll +0)
- **B. Call the police (35%, roll -4)  ← chosen**
- C. Become a masked vigilante (35%, roll -4, hard, ☠️ deadly)
- D. Walk away (60%, roll +1, easy)

🎲 **17 -4 = 13** → **Mild success** (Course certificate +1, Gaming PC +1, Very easily bored -2, ⚡ 💥 Every mirror in town broke at once -4)

> The police catch one mugger. The other escapes over a fence and leaves a shoe behind. An officer promises to find its owner.

**Effects:** Happiness +2, Stress -1  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -7; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -1  
**Now:** Happiness 69 (+2) · Health 100 · Fitness 42 · Intelligence 55 · Social 41 (-1) · Stress 30 (-1) · Money 461 (+12)

## Day 140 · Age 30 · A Lifetime Supply of Spoons
`money_lifetime_supply` · money_madness · Sharing a flat, income 26/day, rent 5/day

- A. Sell them online (65%, roll +2)
- B. Build a spoon fortress (70%, roll +3)
- **C. Become a spoon musician (75%, roll +4)  ← chosen**
- D. Demand they take them back (65%, roll +2)

🎲 **17 +4 = 21** → **High success** (Online cult following +1, Second-hand car +1, Fancy kitchen +1, Cheerful +1)

> You master spoon percussion and form 'The Cutlery Chaos'. Your first gig sells out and someone throws a fork on stage in tribute.

**Effects:** Social +10, Happiness +7  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -7; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -2  
**Now:** Happiness 75 (+6) · Health 100 · Fitness 42 · Intelligence 55 · Social 50 (+9) · Stress 30 · Money 473 (+12)

🎂 *Birthday! Now 31.*

## Day 141 · Age 31 · The Garage Invention
`invent_garage_disaster` · inventions · Sharing a flat, income 26/day, rent 5/day

- A. Switch it on full power (40%, roll -3, hard, ☠️ deadly)
- B. Test it on one small chore (55%, roll +0)
- C. Sell it to a neighbour (70%, roll +3)
- **D. Run away from the garage (75%, roll +4)  ← chosen**

🎲 **19 +4 = 23** → **High success** (Health +3, Gym membership +1, Spider powers +2, Very couch potato -2)

> You sprint out just as the machine gives a cheerful toot and quietly powers down. You come back the next day and decide to use the parts to make a nice birdhouse instead.

**Effects:** Health +7, Stress -7  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -7; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -2  
**Now:** Happiness 74 (-1) · Health 100 · Fitness 42 · Intelligence 55 · Social 49 (-1) · Stress 23 (-7) · Money 485 (+12)

## Day 142 · Age 31 · The Very Nice Neighbour
`neighbour_too_friendly` · neighbours · Sharing a flat, income 26/day, rent 5/day

🪆 *Omen: A cursed doll on the doorstep (-5 to every roll)*

- A. Confront him directly (40%, roll -3)
- **B. Out-nice him (55%, roll +0)  ← chosen**
- C. Investigate at night (50%, roll -1)
- D. Just enjoy the casseroles (40%, roll -3)

🎲 **9 +0 = 9** → **Mild failure** (Social, Happiness +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Cheerful +1, ⚡ 🪆 A cursed doll on the doorstep -5)

> Your muffins arrive just as Barnaby hands you a quilt embroidered with your life story. You feel underprepared and slightly watched.

**Effects:** Social -5, Happiness -3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -8; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -1  
**Now:** Happiness 71 (-3) · Health 100 · Fitness 42 · Intelligence 55 · Social 43 (-6) · Stress 23 · Money 496 (+11)

## Day 143 · Age 31 · Countdown Next Door
`neighbour_garden_rocket` · neighbours · Sharing a flat, income 26/day, rent 5/day

🐈‍⬛ *Omen: A black cat crossed the path (-1 to every roll)*

- A. Become co-pilot (50%, roll -1, hard, ☠️ deadly)
- B. Run mission control (50%, roll -1)
- **C. Sell tickets to the launch (65%, roll +2)  ← chosen**
- D. Report it to the council (55%, roll +0)

🎲 **14 +2 = 16** → **High success** (Social, Money +1, Online cult following +1, Second-hand car +1, 🐈‍⬛ A black cat crossed the path -1)

> The whole town turns up. You sell out of hot dogs, deckchairs and mugs. Dolores is delighted with her share.

**Effects:** Money +15, Social +7  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -8; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -1  
**Now:** Happiness 71 · Health 100 · Fitness 42 · Intelligence 55 · Social 49 (+6) · Stress 23 · Money 522 (+26)

## Day 144 · Age 31 · The Secret Gift Exchange
`season_festive_secret_gift` · seasonal · Sharing a flat, income 26/day, rent 5/day

- **A. Hunt down the perfect gift (65%, roll +2, costs 15)  ← chosen**
- B. Regift something from the cupboard (65%, roll +2)
- C. Make something by hand (70%, roll +3)
- D. Swap names with your best friend (65%, roll +2)
- E. 🎲 Let fate decide

🎲 **3 +2 = 5** → **High failure** (Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2)

> You get so carried away you go well over the spending limit. The organiser gives you a lecture about fairness in front of everyone.

**Effects:** Money -15, Social -5  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -8; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -1  
**Now:** Happiness 71 · Health 100 · Fitness 42 · Intelligence 55 · Social 43 (-6) · Stress 23 · Money 518 (-4)

## Day 145 · Age 31 · The Cursed Car Boot Bargain
`super_car_boot_curse` · supernatural · Sharing a flat, income 26/day, rent 5/day

- A. Sell it at the next car boot (70%, roll +3)
- B. Hire an exorcist (65%, roll +2, costs 22)
- **C. Befriend the clown (75%, roll +4)  ← chosen**
- D. Read the small print (55%, roll +0)

🎲 **16 +4 = 20** → **High success** (Online cult following +1, Second-hand car +1, Fancy kitchen +1, Cheerful +1)

> You name it Mr Biscuits and start leaving it a cup of tea. In return it scares off burglars and occasionally finds your lost keys. Best 50p you ever spent.

**Effects:** Happiness +10, Social +5  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -8; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3  
**Now:** Happiness 79 (+8) · Health 100 · Fitness 42 · Intelligence 55 · Social 47 (+4) · Stress 23 · Money 529 (+11)

## Day 146 · Age 31 · The Sneeze Heard Round the World
`net_viral_sneeze` · internet_fame · Sharing a flat, income 26/day, rent 5/day

- A. Become the Sneeze Person (60%, roll +1, hard)
- **B. Sign with the cereal company (55%, roll +0)  ← chosen**
- C. Delete everything and hide (65%, roll +2)
- D. Claim the fan did it (65%, roll +2)
- E. 🎲 Let fate decide

🎲 **14 +0 = 14** → **Mild success** (Course certificate +1, Gaming PC +1, Very easily bored -2)

> You get the advert, but they cut your face out. Only the sneeze remains. The cheque is smaller, but still a cheque.

**Effects:** Money +11, Stress -2  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -9; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3  
**Now:** Happiness 77 (-2) · Health 100 · Fitness 42 · Intelligence 55 · Social 46 (-1) · Stress 21 (-2) · Money 550 (+21)

## Day 147 · Age 31 · The Volcano Wing Challenge
`food_chilli_contest` · food_disasters · Sharing a flat, income 26/day, rent 5/day

- A. Eat all twelve wings (55%, roll +0, hard, ☠️ deadly)
- **B. Smuggle in a pint of milk (55%, roll +0)  ← chosen**
- C. Bribe the chef (70%, roll +3, costs 15)
- D. Become the commentator (80%, roll +5)

🎲 **19 +0 = 19** → **High success** (Course certificate +1, Gaming PC +1, Very easily bored -2)

> You sip discreetly between wings and finish a respectable second place. Nobody suspects a thing.

**Effects:** Social +7, Happiness +7  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -9; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4  
**Now:** Happiness 81 (+4) · Health 100 · Fitness 42 · Intelligence 55 · Social 52 (+6) · Stress 21 · Money 560 (+10)

🎂 *Birthday! Now 32.*

## Day 148 · Age 32 · The Parrot Will See You Now
`job_parrot_interview` · weird_jobs · Sharing a flat, income 26/day, rent 5/day

- A. Answer every question seriously (65%, roll +2)
- B. Squawk back at him (80%, roll +5)
- **C. Bribe him with a cracker (70%, roll +3)  ← chosen**
- D. Ask who's interviewing who (70%, roll +3)
- E. 🎲 Let fate decide

🎲 **14 +3 = 17** → **High success** (Money +2, In high spirits +1)

> Mr Pickles accepts the cracker and stamps your application with his foot. You start Monday. You suspect this is how the CEO got hired too.

**Effects:** Money +15, Stress -5  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -9; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3  
**Now:** Happiness 79 (-2) · Health 100 · Fitness 42 · Intelligence 55 · Social 51 (-1) · Stress 16 (-5) · Money 585 (+25)

## Day 149 · Age 32 · The Great Spoon Debate
`net_spoon_war` · internet_fame · Sharing a flat, income 26/day, rent 5/day

- A. Write a 40-page rebuttal (55%, roll +0)
- B. Challenge them to a soup-off (55%, roll +0, hard)
- C. Switch to chopsticks (70%, roll +3)
- **D. Log off and go outside (65%, roll +2)  ← chosen**

🎲 **13 +2 = 15** → **High success** (Stress +2)

> You go for a long walk, feel at peace, and come back to find the thread has moved on to arguing about forks.

**Effects:** Stress -10, Health +5  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -10; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3, Stress +1  
**Now:** Happiness 77 (-2) · Health 100 · Fitness 42 · Intelligence 55 · Social 50 (-1) · Stress 7 (-9) · Money 594 (+9)

🏃 **Activities: Study at the library** · 🎲 8 +0 = 8 → Mild failure  
> You fall asleep on a book about the Romans and wake up with Latin printed backwards on your cheek.

**Effects:** Intelligence -2, Stress +1

## Day 150 · Age 32 · Snowed In (Literally)
`season_festive_snow_globe` · seasonal · Sharing a flat, income 26/day, rent 5/day

- **A. Shake your way out (75%, roll +4)  ← chosen**
- B. Befriend the tiny snowman (65%, roll +2)
- C. Wave for help (70%, roll +3)
- D. Enjoy the snow globe life (75%, roll +4)
- E. 🎲 Let fate decide

🎲 **9 +4 = 13** → **Mild success** (Health +3, Gym membership +1, Spider powers +2, Very couch potato -2)

> You get out, but you're still covered in fake snow. For the rest of December you leave a trail of glitter wherever you go.

**Effects:** Happiness +3, Health +2  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -10; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3, Stress +1  
**Now:** Happiness 78 (+1) · Health 100 · Fitness 42 · Intelligence 53 · Social 49 (-1) · Stress 9 (+1) · Money 603 (+9)

🏃 **Activities: Quiet drinks with friends** · 🎲 6 +2 = 8 → Mild failure  
> Everyone's tired and the conversation dies twice. You all go home early, pretending that was the plan.

**Effects:** Social -2, Stress +2

## Day 151 · Age 32 · The Oddly Specific Fortune Teller
`super_specific_fortune` · supernatural · Sharing a flat, income 26/day, rent 5/day

💇 *Omen: A great hair day (+1 to every roll)*

- **A. Accept the sandwich (80%, roll +5)  ← chosen**
- B. Refuse the sandwich (75%, roll +4)
- C. Ask Zelda for more details (70%, roll +3)
- D. Become a fortune teller too (70%, roll +3)

🎲 **14 +5 = 19** → **High success** (Health, Happiness +3, Gym membership +1, Fancy kitchen +1, Spider powers +2, Cheerful +1, Very couch potato -2, 💇 A great hair day +1, capped at ±5)

> You take a bite. It's the best sandwich you've ever eaten. Clive turns out to own a sandwich empire and offers you a job as Chief Taster.

**Effects:** Happiness +7, Money +15  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -10; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Stress +1  
**Now:** Happiness 82 (+4) · Health 100 · Fitness 42 · Intelligence 53 · Social 46 (-1) · Stress 12 (+1) · Money 627 (+24)

## Day 152 · Age 32 · A Lifetime Supply of Spoons
`money_lifetime_supply` · money_madness · Sharing a flat, income 26/day, rent 5/day

- A. Sell them online (70%, roll +3)
- B. Build a spoon fortress (75%, roll +4)
- **C. Become a spoon musician (80%, roll +5)  ← chosen**
- D. Demand they take them back (75%, roll +4)

🎲 **2 +5 = 7** → **Mild failure** (Happiness, Social +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Cheerful +1, In high spirits +1, capped at ±5)

> Your first gig is cut short when the landlord confiscates your spoons. The audience claps, mostly with relief.

**Effects:** Social -5, Happiness -3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -11; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3  
**Now:** Happiness 77 (-5) · Health 100 · Fitness 42 · Intelligence 53 · Social 40 (-6) · Stress 12 · Money 635 (+8)

🏃 **Activities: A big night out** · 🎲 14 +1 = 15 → High success  
> A brilliant night. You dance, you laugh, you sing badly and loudly, and you get home happy and very tired.

**Effects:** Money -15, Social +7, Happiness +5, Stress -5

## Day 153 · Age 32 · The Accidental Parade
`travel_accidental_parade` · travel_mishaps · Sharing a flat, income 26/day, rent 5/day

- **A. Wave like royalty (80%, roll +5)  ← chosen**
- B. Do a dance routine (80%, roll +5)
- C. Quietly slip away (70%, roll +3)
- D. Sell the sash online (70%, roll +3)
- E. 🎲 Let fate decide

🎲 **9 +5 = 14** → **Mild success** (Social, Happiness +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Cheerful +1, In high spirits +1, capped at ±5)

> The crowd likes you, but you're made Deputy Marrow, which mostly means carrying the giant vegetable's watering can.

**Effects:** Social +5, Happiness +3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -10; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Stress +1  
**Now:** Happiness 82 · Health 100 · Fitness 42 · Intelligence 53 · Social 51 (+4) · Stress 8 (+1) · Money 629 (+9)

## Day 154 · Age 32 · The Secret Gift Exchange
`season_festive_secret_gift` · seasonal · Sharing a flat, income 26/day, rent 5/day

- **A. Hunt down the perfect gift (70%, roll +3, costs 15)  ← chosen**
- B. Regift something from the cupboard (75%, roll +4)
- C. Make something by hand (75%, roll +4)
- D. Swap names with your best friend (70%, roll +3)

🎲 **7 +3 = 10** → **Mild success** (Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> Your gift is nice, though they already have three of them. They thank you warmly and say 'you can never have too many'.

**Effects:** Money -15, Social +5, Happiness +3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -10; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Stress +1  
**Now:** Happiness 82 · Health 100 · Fitness 42 · Intelligence 53 · Social 55 (+4) · Stress 9 (+1) · Money 623 (-6)

🎂 *Birthday! Now 33.*

## Day 155 · Age 33 · The Lodger in the Back Seat
`pet_raccoon_car` · pets_and_animals · Sharing a flat, income 26/day, rent 5/day

- A. Politely evict it (70%, roll +3)
- B. Charge it rent (80%, roll +5)
- **C. Drive off with it inside (60%, roll +1, hard)  ← chosen**
- D. Sell the car, raccoon included (70%, roll +3)

🎲 **17 +1 = 18** → **High success** (Health, Stress +3, Gym membership +1, Spider powers +2, Very couch potato -2, Cautious -1, In high spirits +1, Hard option -3)

> The raccoon turns out to be an excellent co-pilot. It reads the map, picks great music and hisses at tailgaters. Best road trip ever.

**Effects:** Happiness +15, Social +7, Stress -7 · follow-up `pet_raccoon_returns` on day 165  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -10; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Stress +2  
**Now:** Happiness 92 (+10) · Health 100 · Fitness 42 · Intelligence 53 · Social 61 (+6) · Stress 4 (-5) · Money 632 (+9)

## Day 156 · Age 33 · The Sneeze Heard Round the World
`net_viral_sneeze` · internet_fame · Sharing a flat, income 26/day, rent 5/day

- A. Become the Sneeze Person (65%, roll +2, hard)
- **B. Sign with the cereal company (60%, roll +1)  ← chosen**
- C. Delete everything and hide (75%, roll +4)
- D. Claim the fan did it (70%, roll +3)

🎲 **13 +1 = 14** → **Mild success** (Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> You get the advert, but they cut your face out. Only the sneeze remains. The cheque is smaller, but still a cheque.

**Effects:** Money +11, Stress -2  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -11; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Stress +2  
**Now:** Happiness 88 (-4) · Health 100 · Fitness 42 · Intelligence 53 · Social 60 (-1) · Stress 4 · Money 651 (+19)

🏃 **Activities: Train with your membership** · 🎲 14 +0 = 14 → Mild success  
> A decent workout, cut short when someone takes your favourite bench and refuses to make eye contact.

**Effects:** Fitness +3, Stress -2 · flags gym_regular

## Day 157 · Age 33 · The Great Cheese Chase
`sport_cheese_chase` · sports_and_competitions · Sharing a flat, income 26/day, rent 5/day

- A. Sprint after the cheese (60%, roll +1, hard, ☠️ deadly)
- B. Roll down like a log (80%, roll +5)
- C. Bring a snowboard (75%, roll +4)
- **D. Run the cheese betting stall (90%, roll +7, easy)  ← chosen**

🎲 **10 +7 = 17** → **High success** (Money, Intelligence +2, Course certificate +1, Gaming PC +1, Very easily bored -2, Cautious +1, In high spirits +1, Easy option +3)

> You run the most profitable cheese book in history and buy everyone in the ambulance a pint.

**Effects:** Money +11, Stress -3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -11; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Stress +2  
**Now:** Happiness 85 (-3) · Health 100 · Fitness 45 · Intelligence 53 · Social 59 (-1) · Stress 2 · Money 670 (+19)

## Day 158 · Age 33 · Professional Mattress Tester
`job_mattress_tester` · weird_jobs · Sharing a flat, income 26/day, rent 5/day

- A. Sleep with total commitment (80%, roll +5)
- B. Write brutally honest reviews (60%, roll +1)
- **C. Bounce on every bed (80%, roll +5)  ← chosen**
- D. Unionise the display beds (75%, roll +4)
- E. 🎲 Let fate decide

🎲 **16 +5 = 21** → **High success** (Health, Happiness +3, Gym membership +1, Fancy kitchen +1, Spider powers +2, Cheerful +1, Very couch potato -2, In high spirits +1, capped at ±5)

> You discover one mattress has the perfect bounce and invent a new sport on the spot. Children queue to watch. You are a local legend.

**Effects:** Happiness +10, Health +5, Social +5  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -11; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Stress +2  
**Now:** Happiness 91 (+6) · Health 100 · Fitness 45 · Intelligence 53 · Social 63 (+4) · Stress 4 (+2) · Money 678 (+8)

## Day 159 · Age 33 · The Volcano Wing Challenge
`food_chilli_contest` · food_disasters · Sharing a flat, income 26/day, rent 5/day

- A. Eat all twelve wings (60%, roll +1, hard, ☠️ deadly)
- B. Smuggle in a pint of milk (60%, roll +1)
- C. Bribe the chef (80%, roll +5, costs 15)
- **D. Become the commentator (80%, roll +5)  ← chosen**

🎲 **9 +5 = 14** → **Mild success** (Social, Happiness +2, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Cheerful +1, In high spirits +1, capped at ±5)

> Your commentary goes down well, though you call the winner by the wrong name all night. They're too busy crying to correct you.

**Effects:** Social +3, Happiness +3, Stress -1  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -12; Work Stress +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -1, Stress +2  
**Now:** Happiness 90 (-1) · Health 100 · Fitness 45 · Intelligence 53 · Social 64 (+1) · Stress 5 (+1) · Money 685 (+7)

## Day 160 · Age 33 · Locked In with a Stranger
`date_escape_room` · dating_disasters · Sharing a flat, income 26/day, rent 5/day

🥠 *Omen: An ominous fortune cookie (-1 to every roll)*

- A. Solve the puzzles together (70%, roll +3)
- B. Break down the door (75%, roll +4)
- **C. Hold a romantic duck picnic (80%, roll +5)  ← chosen**
- D. Let Persimmon lead (75%, roll +4)
- E. 🎲 Let fate decide

🎲 **9 +5 = 14** → **Mild success** (Happiness, Stress +3, Fancy kitchen +1, Cheerful +1, In high spirits +1, 🥠 An ominous fortune cookie -1)

> The picnic is lovely, though a duck squeaks loudly in the middle of your best line. Persimmon laughs and asks to see you again.

**Effects:** Happiness +5, Stress -3 · sets partner = dating  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -12; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Stress +2  
**Now:** Happiness 92 (+2) · Health 100 · Fitness 45 · Intelligence 53 · Social 63 (-1) · Stress 4 (-1) · Money 691 (+6)
**Life change:** Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

🌱 *Meet Marley: Shy, Grumpy, Very driven, Very cautious, Big spender · Good match*

## Day 161 · Age 33 · Something Went Ping
`fitness_gym_injury` · fitness · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- A. Rest it properly (80%, roll +5)
- **B. Train through the pain (75%, roll +4)  ← chosen**
- C. See a physio (80%, roll +5, costs 22)
- D. 🎲 Let fate decide

🎲 **10 +4 = 14** → **Mild success** (Fitness, Health +2, Gym membership +1, Spider powers +2, Very couch potato -2, In high spirits +1)

> You train gently and it slowly settles, though you groan every time you sit down.

**Effects:** Health -5, Fitness +2, Happiness +2 · flags -gym_regular  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -12; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -5, Stress +2  
**Now:** Happiness 91 (-1) · Health 97 (-3) · Fitness 47 (+2) · Intelligence 53 · Social 62 (-1) · Stress 6 (+2) · Money 697 (+6)

🎂 *Birthday! Now 34.*

## Day 162 · Age 34 · The Perpetual Motion Machine
`invent_perpetual_motion` · inventions · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- A. Switch it on properly (40%, roll -3, hard)
- B. Patent it first (60%, roll +1, costs 15)
- **C. Show it to your best friend (75%, roll +4)  ← chosen**
- D. Smash it with a hammer (75%, roll +4)

🎲 **6 +4 = 10** → **Mild success** (Social +1, Online cult following +1, Second-hand car +1, In high spirits +1)

> your best friend is impressed but thinks it's a fidget spinner. Half the awe.

**Effects:** Social +3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -12; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -5, Social -1, Stress +1  
**Now:** Happiness 88 (-3) · Health 99 (+2) · Fitness 47 · Intelligence 53 · Social 63 (+1) · Stress 7 (+1) · Money 703 (+6)

## Day 163 · Age 34 · Snowed In (Literally)
`season_festive_snow_globe` · seasonal · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- A. Shake your way out (80%, roll +5)
- **B. Befriend the tiny snowman (75%, roll +4)  ← chosen**
- C. Wave for help (80%, roll +5)
- D. Enjoy the snow globe life (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **2 +4 = 6** → **Mild failure** (Social +1, Online cult following +1, Second-hand car +1, In high spirits +1)

> The snowman is friendly but only speaks in jingles. You learn nothing useful and hum 'Jingle Bells' for a week once you finally escape.

**Effects:** Stress +3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -12; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +1; Everyday life Happiness -4, Stress +1  
**Now:** Happiness 86 (-2) · Health 100 (+1) · Fitness 47 · Intelligence 53 · Social 62 (-1) · Stress 11 (+4) · Money 709 (+6)

## Day 164 · Age 34 · The Accidental Parade
`travel_accidental_parade` · travel_mishaps · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- A. Wave like royalty (80%, roll +5)
- **B. Do a dance routine (80%, roll +5)  ← chosen**
- C. Quietly slip away (65%, roll +2)
- D. Sell the sash online (70%, roll +3)
- E. 🎲 Let fate decide

🎲 **11 +5 = 16** → **High success** (Health +3, Gym membership +1, Spider powers +2, Very couch potato -2, In high spirits +1)

> Your interpretive 'dance of the hungry gardener' goes viral. The festival makes it the official dance. Children learn it in schools.

**Effects:** Stress +3, Happiness +10, Health +5, Social +5  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -12; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -1  
**Now:** Happiness 92 (+6) · Health 100 · Fitness 47 · Intelligence 53 · Social 65 (+3) · Stress 14 (+3) · Money 715 (+6)

🏃 **Activities: Study at the library** · 🎲 9 +1 = 10 → Mild success  
> You learn quite a lot, mostly about the man at the next table who reads with his lips moving.

**Effects:** Intelligence +2, Stress -1

## Day 165 · Age 34 · The Raccoon Returns
`pet_raccoon_returns` · pets_and_animals · follow-up · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- **A. Negotiate (75%, roll +4)  ← chosen**
- B. Join the protest (80%, roll +5)
- C. Out-raccoon them (80%, roll +5)
- D. Start a raccoon business (80%, roll +5)

🎲 **19 +4 = 23** → **High success** (Intelligence, Social +1, Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> You agree to one bin night a week of 'unrestricted access'. The raccoons sign the treaty with muddy paw prints. Peace in our time.

**Effects:** Stress -10, Social +7  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -12; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -2, Stress +2  
**Now:** Happiness 89 (-3) · Health 100 · Fitness 47 · Intelligence 55 · Social 69 (+4) · Stress 5 (-8) · Money 721 (+6)

## Day 166 · Age 34 · A Lifetime Supply of Spoons
`money_lifetime_supply` · money_madness · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- A. Sell them online (75%, roll +4)
- B. Build a spoon fortress (75%, roll +4)
- **C. Become a spoon musician (80%, roll +5)  ← chosen**
- D. Demand they take them back (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **14 +5 = 19** → **High success** (Happiness, Social +2, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Cheerful +1, In high spirits +1, capped at ±5)

> You master spoon percussion and form 'The Cutlery Chaos'. Your first gig sells out and someone throws a fork on stage in tribute.

**Effects:** Social +10, Happiness +7  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -12; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -3, Stress +1  
**Now:** Happiness 92 (+3) · Health 100 · Fitness 47 · Intelligence 55 · Social 75 (+6) · Stress 6 (+1) · Money 727 (+6)

## Day 167 · Age 34 · Mutiny on the Golden Years
`travel_pensioner_cruise` · travel_mishaps · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- A. Join the mutiny (75%, roll +4)
- **B. Lead a counter-mutiny (65%, roll +2, hard)  ← chosen**
- C. Negotiate peace (70%, roll +3)
- D. Hide in the sauna (80%, roll +5)

🎲 **3 +2 = 5** → **High failure** (Health, Social +2, Online cult following +1, Second-hand car +1, Gym membership +1, Spider powers +2, Very couch potato -2, Cautious -1, In high spirits +1, Hard option -3)

> The pensioners see you coming from a mile away. They have been doing this since before you were born. You are tied up with a very nice scarf.

**Effects:** Stress +5, Health -10, Happiness -5  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -13; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -4, Social -3, Stress +1  
**Now:** Happiness 85 (-7) · Health 92 (-8) · Fitness 47 · Intelligence 55 · Social 71 (-4) · Stress 12 (+6) · Money 732 (+5)

## Day 168 · Age 34 · The Mascot of Defeat
`job_failing_mascot` · weird_jobs · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

🐦 *Omen: A bird pooed on your head (+1 to every roll)*

- A. Do an inspirational dance (80%, roll +5)
- B. Start a fight with their mascot (80%, roll +5)
- **C. Secretly coach the team (65%, roll +2)  ← chosen**
- D. Hide inside the costume (80%, roll +5)

🎲 **20 +2 = 22** → **Extreme success** (Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1, 🐦 A bird pooed on your head +1)

> Your tactics are so good the Turnips win, the manager resigns in your favour and your whispered team talks become a bestselling coaching book.

**Effects:** Intelligence +10, Social +7, Money +12  
**Daily life:** Wages Money +26; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -13; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -4, Social -3, Intelligence -1  
**Now:** Happiness 83 (-2) · Health 94 (+2) · Fitness 47 · Intelligence 64 (+9) · Social 74 (+3) · Stress 12 · Money 753 (+21)

🎂 *Birthday! Now 35.*

🏃 **Activities: Train with your membership** · 🎲 5 +1 = 6 → Mild failure  
> You scan your card, change, look at the weights, and somehow end up in the café with a muffin.

**Effects:** Happiness -2 · flags gym_regular

## Day 169 · Age 35 · Grandma Goes Pro
`family_extreme_grandparent` · family_chaos · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- A. Join her team (50%, roll -1, hard)
- **B. Be her hype person (80%, roll +5)  ← chosen**
- C. Stage an intervention (75%, roll +4)
- D. Ask for a cut of her money (80%, roll +5)

🎲 **19 +5 = 24** → **High success** (Social, Health +2, Online cult following +1, Second-hand car +1, Gym membership +1, Spider powers +2, Very couch potato -2, In high spirits +1, capped at ±5)

> Your hype is legendary. The crowd chants your name. Nana gets you a sponsorship deal for a brand of very loud whistles.

**Effects:** Social +10, Happiness +7  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -13; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -4, Social -4, Intelligence -1  
**Now:** Happiness 86 (+5) · Health 96 (+2) · Fitness 47 · Intelligence 63 (-1) · Social 79 (+5) · Stress 12 · Money 758 (+5)

## Day 170 · Age 35 · Everything, All at Once
`crisis_everything_at_once` · crisis · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- A. Do all three at once (50%, roll -1, hard)
- B. Skip the wedding (75%, roll +4)
- **C. Send a lookalike to the audit (80%, roll +5)  ← chosen**
- D. Hide in a removal box (75%, roll +4)

🎲 **8 +5 = 13** → **Mild success** (Social +2, Online cult following +1, Second-hand car +1, In high spirits +1)

> The auditor seems suspicious but lets it go. A small refund, half the stress. Your cousin wants a cut.

**Effects:** Money +11, Stress -2  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -13; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -4, Social -3, Intelligence -1, Stress +1  
**Now:** Happiness 84 (-2) · Health 98 (+2) · Fitness 47 · Intelligence 62 (-1) · Social 75 (-4) · Stress 11 (-1) · Money 774 (+16)

🏃 **Activities: Study at the library** · 🎲 13 +2 = 15 → High success  
> A long, quiet afternoon of reading. You leave with a head full of facts and a strong desire to share them.

**Effects:** Intelligence +5, Stress -3

## Day 171 · Age 35 · The New Neighbour
`friend_new_neighbour` · friends · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- A. Bring round a welcome cake (80%, roll +5, costs 8)
- **B. Ask about the canoe (75%, roll +4)  ← chosen**
- C. Help them unpack (65%, roll +2, hard)
- D. Keep yourself to yourself (95%, roll +8, easy)
- E. 🎲 Let fate decide

🎲 **4 +4 = 8** → **Mild failure** (Intelligence, Social +1, Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> The story is about a canoe they found in a skip. It takes forty minutes to tell and has no ending. You smile, nod and go home.

**Effects:** Social -3, Intelligence -2  
**Daily life:** Wages Money +26; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -14; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -4, Social -2, Intelligence -1, Stress +1  
**Now:** Happiness 82 (-2) · Health 100 (+2) · Fitness 47 · Intelligence 64 (-3) · Social 69 (-6) · Stress 9 (+1) · Money 782 (+8)

## Day 172 · Age 35 · The Glowing Mushroom
`food_mystery_mushroom` · food_disasters · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- **A. Eat the whole thing (80%, roll +5)  ← chosen**
- B. Just give it a little lick (95%, roll +8, easy)
- C. Sell it to a fancy restaurant (75%, roll +4)
- D. Put it back and walk away (75%, roll +4)
- E. 🎲 Let fate decide

🎲 **12 +5 = 17** → **High success** (Health +3, Gym membership +1, Spider powers +2, Very couch potato -2, In high spirits +1)

> It tastes of pepper and lightning. You feel sharper, happier, and you can suddenly do the crossword in pen.

**Effects:** Intelligence +7, Happiness +5  
**Daily life:** Wages Money +26; Clever at work Money +5; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -14; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -1, Intelligence -1, Stress +1  
**Now:** Happiness 85 (+3) · Health 100 · Fitness 47 · Intelligence 70 (+6) · Social 67 (-2) · Stress 10 (+1) · Money 791 (+9)

## Day 173 · Age 35 · The Great Reunion Cook-Off
`family_reunion_cookoff` · family_chaos · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

🐈‍⬛ *Omen: A black cat crossed the path (-1 to every roll)*

- A. Cook your signature dish (65%, roll +2)
- B. Sabotage the competition (70%, roll +3)
- **C. Volunteer as judge (80%, roll +5)  ← chosen**
- D. Order a takeaway (70%, roll +3, costs 15)

🎲 **13 +5 = 18** → **High success** (Health, Social +2, Online cult following +1, Second-hand car +1, Gym membership +1, Spider powers +2, Very couch potato -2, In high spirits +1, 🐈‍⬛ A black cat crossed the path -1)

> You eat 37 dishes, give everyone a diplomatic 'joint first place' and are hailed as the family's wisest member. Nobody remembers who won.

**Effects:** Social +10, Happiness +7, Health +3  
**Daily life:** Wages Money +26; Clever at work Money +5; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -14; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -3, Intelligence -1, Stress +1  
**Now:** Happiness 89 (+4) · Health 100 · Fitness 47 · Intelligence 69 (-1) · Social 73 (+6) · Stress 11 (+1) · Money 800 (+9)

## Day 174 · Age 35 · Too Rich to Function
`money_buy_volcano` · money_madness · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- A. Buy the volcano (50%, roll -1, hard, costs 200, ☠️ deadly)
- B. Solid-gold hamster wheel (80%, roll +5, costs 120)
- **C. The face-shaped island (80%, roll +5, costs 250)  ← chosen**
- D. Give it all to a pigeon charity (80%, roll +5, costs 100)

🎲 **18 +5 = 23** → **High success** (Money, Social +2, Online cult following +1, Second-hand car +1, In high spirits +1)

> Sailors use your island's nose as a landmark. Tourists pay to picnic on your eyebrows. Somehow, it turns a profit.

**Effects:** Money -250, Happiness +10, Social +7  
**Daily life:** Wages Money +26; Clever at work Money +5; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -9; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -3, Intelligence -1, Stress +1  
**Now:** Happiness 95 (+6) · Health 100 · Fitness 47 · Intelligence 68 (-1) · Social 76 (+3) · Stress 12 (+1) · Money 564 (-236)

🏃 **Activities: Train with your membership** · 🎲 18 +1 = 19 → High success  
> You get your money's worth for once: a full session, a long shower and a smug walk home.

**Effects:** Fitness +7, Stress -5 · flags gym_regular

## Day 175 · Age 35 · Grandma Goes Pro
`family_extreme_grandparent` · family_chaos · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- **A. Join her team (50%, roll -1, hard)  ← chosen**
- B. Be her hype person (80%, roll +5)
- C. Stage an intervention (75%, roll +4)
- D. Ask for a cut of her money (80%, roll +5)

🎲 **6 -1 = 5** → **High failure** (Intelligence, Stress +2, Course certificate +1, Gaming PC +1, Very easily bored -2, Cautious -1, In high spirits +1, Hard option -3)

> You accidentally use the 'surrender' button 4 seconds in. Nana unfollows you on every platform and changes the Wi-Fi password.

**Effects:** Stress +5, Happiness -11, Social -7, Money -9  
**Daily life:** Wages Money +26; Clever at work Money +5; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -9; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -1, Intelligence -1  
**Now:** Happiness 82 (-13) · Health 100 · Fitness 54 · Intelligence 67 (-1) · Social 67 (-9) · Stress 12 (+5) · Money 569 (+5)

🎂 *Birthday! Now 36.*

🏃 **Activities: Sign up for an evening course** · 🎲 9 +2 = 11 → Mild success  
> The course is great, but you sit next to someone who answers every question before it's asked. The exam is in a few days.

**Effects:** Money -22, Stress +5, Intelligence +3 · follow-up `course_exam` on day 180

## Day 176 · Age 36 · The Cat Has Opinions
`pet_genius_cat` · pets_and_animals · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- A. Ask it for life advice (70%, roll +3)
- B. Put it to work (80%, roll +5)
- **C. Reassert dominance (80%, roll +5)  ← chosen**
- D. Enrol yourself in its classes (65%, roll +2)

🎲 **16 +5 = 21** → **High success** (Happiness +2, Fancy kitchen +1, Cheerful +1, In high spirits +1)

> You stand tall and declare yourself head of the household. The cat blinks slowly. It is willing to let you believe this. For now.

**Effects:** Happiness +7, Stress -5  
**Daily life:** Wages Money +26; Clever at work Money +5; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -9; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -1, Intelligence -1  
**Now:** Happiness 87 (+5) · Health 100 · Fitness 54 · Intelligence 69 (-1) · Social 65 (-2) · Stress 12 (-5) · Money 561 (+14)

## Day 177 · Age 36 · Chef Florian Scorch Needs You
`celeb_chef_kitchen` · celebrity_encounters · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- A. Cook something incredible (70%, roll +3)
- B. Free the lobster (80%, roll +5)
- **C. Out-shout Florian (80%, roll +5)  ← chosen**
- D. Find the toilet (75%, roll +4)
- E. 🎲 Let fate decide

🎲 **18 +5 = 23** → **High success** (Social, Health +2, Online cult following +1, Second-hand car +1, Gym membership +1, Spider powers +2, Very couch potato -2, In high spirits +1, capped at ±5)

> You shout so loudly that Florian is stunned into a calm, polite man. He thanks you for curing him. Ratings triple.

**Effects:** Social +10, Happiness +7, Stress -5  
**Daily life:** Wages Money +26; Clever at work Money +5; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -9; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -3, Intelligence -1, Stress +1, Fitness -1  
**Now:** Happiness 91 (+4) · Health 100 · Fitness 53 (-1) · Intelligence 68 (-1) · Social 71 (+6) · Stress 8 (-4) · Money 575 (+14)

## Day 178 · Age 36 · The Goose Remembers
`pet_goose_vendetta` · pets_and_animals · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- A. Offer a peace loaf (80%, roll +5)
- B. Challenge it to a duel (60%, roll +1, hard, ☠️ deadly)
- C. Hire a goose lawyer (70%, roll +3, costs 15)
- **D. Move to another town (75%, roll +4)  ← chosen**

🎲 **10 +4 = 14** → **Mild success** (Stress +3, In high spirits +1)

> The new town is lovely, although now and then you hear a distant honk on the wind. Probably nothing. Probably.

**Effects:** Stress -5, Happiness +2  
**Daily life:** Wages Money +26; Clever at work Money +5; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -10; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -2, Intelligence -1, Stress +2  
**Now:** Happiness 90 (-1) · Health 100 · Fitness 53 · Intelligence 67 (-1) · Social 68 (-3) · Stress 5 (-3) · Money 588 (+13)

🏃 **Activities: A big night out** · 🎲 5 +4 = 9 → Mild failure  
> The queue is long, the club is cold and the DJ only plays songs about tractors. You don't remember much after that, and you wake up worried.

**Effects:** Money -15, Happiness -2 · follow-up `night_out_morning_after` on day 180

## Day 179 · Age 36 · The Secret Gift Exchange
`season_festive_secret_gift` · seasonal · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

🍀 *Omen: A four-leaf clover (+2 to every roll)*

- A. Hunt down the perfect gift (80%, roll +5, costs 15)
- **B. Regift something from the cupboard (80%, roll +5)  ← chosen**
- C. Make something by hand (80%, roll +5)
- D. Swap names with your best friend (80%, roll +5)

🎲 **16 +5 = 21** → **High success** (Stress +3, In high spirits +1, 🍀 A four-leaf clover +2, capped at ±5)

> The bath salts you got last year go down a treat. Nobody suspects a thing, and you've saved yourself a trip to the shops.

**Effects:** Stress -5, Happiness +5  
**Daily life:** Wages Money +26; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -10; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -1, Intelligence -1, Stress +2  
**Now:** Happiness 90 (+2) · Health 100 · Fitness 53 · Intelligence 66 (-1) · Social 66 (-2) · Stress 2 (-3) · Money 585 (+12)

## Day 180 · Age 36 · Exam Night
`course_exam` · college · follow-up · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- **A. Revise all afternoon (65%, roll +2)  ← chosen**
- B. Wing it (80%, roll +5)

🎲 **5 +2 = 7** → **Mild failure** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> You revised the wrong chapter with great care. You fail by two marks and the gold sticker stays in the tutor's drawer.

**Effects:** Stress +5, Happiness -2  
**Daily life:** Wages Money +26; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -10; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -1, Intelligence -1, Stress +1, Fitness -1  
**Now:** Happiness 86 (-4) · Health 100 · Fitness 52 (-1) · Intelligence 65 (-1) · Social 64 (-2) · Stress 8 (+6) · Money 597 (+12)

## Day 181 · Age 36 · The Morning After
`night_out_morning_after` · friends · follow-up · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- A. Piece the night together (65%, roll +2)
- B. Apologise to everyone (75%, roll +4)
- **C. Stay in bed all day (80%, roll +5)  ← chosen**

🎲 **5 +5 = 10** → **Mild success** (Health +3, Gym membership +1, Spider powers +2, Very couch potato -2, In high spirits +1)

> You sleep most of the day, waking only to eat toast in bed. Crumbs everywhere, but you feel better.

**Effects:** Stress -3, Health +1  
**Daily life:** Wages Money +26; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -10; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Intelligence -1, Stress +1  
**Now:** Happiness 84 (-2) · Health 100 · Fitness 52 · Intelligence 64 (-1) · Social 63 (-1) · Stress 6 (-2) · Money 609 (+12)

## Day 182 · Age 36 · The Very Nice Neighbour
`neighbour_too_friendly` · neighbours · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- **A. Confront him directly (75%, roll +4)  ← chosen**
- B. Out-nice him (80%, roll +5)
- C. Investigate at night (80%, roll +5)
- D. Just enjoy the casseroles (75%, roll +4)

🎲 **18 +4 = 22** → **High success** (Social, Intelligence +1, Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> There is a long pause. Then the coat whispers "three". You agree to keep their secret in exchange for unlimited casseroles.

**Effects:** Happiness +7, Health +7  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -10; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Intelligence -1, Stress +1  
**Now:** Happiness 88 (+4) · Health 100 · Fitness 52 · Intelligence 63 (-1) · Social 62 (-1) · Stress 7 (+1) · Money 617 (+8)

🎂 *Birthday! Now 37.*

## Day 183 · Age 37 · The Starter Has Started
`food_sentient_sourdough` · food_disasters · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- **A. Bake it immediately (75%, roll +4)  ← chosen**
- B. Adopt it as family (80%, roll +5)
- C. Enter it in a talent show (75%, roll +4)
- D. Flee the kitchen (75%, roll +4)

🎲 **15 +4 = 19** → **High success** (Health, Intelligence +2, Course certificate +1, Gaming PC +1, Gym membership +1, Spider powers +2, Very easily bored -2, Very couch potato -2, In high spirits +1)

> You wrestle it into the oven. The result is the finest loaf ever baked. It is still muttering, but very quietly, and it tastes incredible.

**Effects:** Health +7, Happiness +7  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -10; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Intelligence -1, Stress +1, Fitness -1  
**Now:** Happiness 92 (+4) · Health 100 · Fitness 51 (-1) · Intelligence 62 (-1) · Social 61 (-1) · Stress 8 (+1) · Money 625 (+8)

## Day 184 · Age 37 · Something Went Ping
`fitness_gym_injury` · fitness · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- A. Rest it properly (80%, roll +5)
- **B. Train through the pain (75%, roll +4)  ← chosen**
- C. See a physio (80%, roll +5, costs 22)

🎲 **14 +4 = 18** → **High success** (Fitness, Health +2, Gym membership +1, Spider powers +2, Very couch potato -2, In high spirits +1)

> You grit your teeth and carry on. By the end of the week the ping has given up and gone.

**Effects:** Health -5, Fitness +5, Happiness +5 · flags -gym_regular  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -10; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -6, Intelligence -1, Stress +1  
**Now:** Happiness 93 (+1) · Health 97 (-3) · Fitness 56 (+5) · Intelligence 61 (-1) · Social 60 (-1) · Stress 9 (+1) · Money 633 (+8)

## Day 185 · Age 37 · The Parking Ticket Incident
`admin_parking_ticket_incident` · bureaucracy · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

🪐 *Omen: Mercury is in retrograde (-1 to every roll)*

- **A. Pay the fine and apologise (70%, roll +3, costs 38)  ← chosen**
- B. Take it to the United Councils (70%, roll +3)
- C. Declare your car independent (80%, roll +5)
- D. Hide in the bakery (75%, roll +4)
- E. 🎲 Let fate decide

🎲 **2 +3 = 5** → **High failure** (Stress +3, In high spirits +1, 🪐 Mercury is in retrograde -1)

> Your payment is processed in the wrong currency and accidentally collapses the Velmoravian economy. You now owe £30, plus one small country.

**Effects:** Money -38, Stress +7, Happiness -3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -10; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -5, Intelligence -1  
**Now:** Happiness 87 (-6) · Health 99 (+2) · Fitness 56 · Intelligence 60 (-1) · Social 59 (-1) · Stress 16 (+7) · Money 603 (-30)

## Day 186 · Age 37 · The Wardrobe With Opinions
`ghost_possessed_wardrobe` · supernatural · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

🪐 *Omen: Mercury is in retrograde (-1 to every roll)*

- A. Let the ghost pick your outfit (80%, roll +5)
- B. Go out in your pyjamas (70%, roll +3)
- **C. Argue with the wardrobe (60%, roll +1)  ← chosen**
- D. Buy a new, unhaunted wardrobe (65%, roll +2, costs 38)

🎲 **19 +1 = 20** → **High success** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1, 🪐 Mercury is in retrograde -1)

> You make a passionate case for comfortable trainers. The ghost is moved to tears (which drip out of the keyhole) and agrees to a compromise.

**Effects:** Intelligence +7, Happiness +5, Stress -5  
**Daily life:** Wages Money +26; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -10; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +1; Everyday life Happiness -5, Intelligence -1, Stress +1, Fitness -1  
**Now:** Happiness 89 (+2) · Health 100 (+1) · Fitness 55 (-1) · Intelligence 66 (+6) · Social 58 (-1) · Stress 12 (-4) · Money 615 (+12)

## Day 187 · Age 37 · Mutiny on the Golden Years
`travel_pensioner_cruise` · travel_mishaps · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- A. Join the mutiny (75%, roll +4)
- **B. Lead a counter-mutiny (65%, roll +2, hard)  ← chosen**
- C. Negotiate peace (70%, roll +3)
- D. Hide in the sauna (80%, roll +5)

🎲 **20 +2 = 22** → **Extreme success** (Health, Social +2, Online cult following +1, Second-hand car +1, Gym membership +1, Spider powers +2, Very couch potato -2, Cautious -1, In high spirits +1, Hard option -3)

> Your conga line retakes the bridge without a single casualty. The captain gives you a medal, a cash reward and the ship's wheel to keep.

**Effects:** Stress +5, Happiness +22, Money +33  
**Daily life:** Wages Money +26; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -11; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Intelligence -1  
**Now:** Happiness 96 (+7) · Health 100 · Fitness 55 · Intelligence 65 (-1) · Social 57 (-1) · Stress 17 (+5) · Money 659 (+44)

## Day 188 · Age 37 · The Great Reunion Cook-Off
`family_reunion_cookoff` · family_chaos · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- **A. Cook your signature dish (70%, roll +3)  ← chosen**
- B. Sabotage the competition (75%, roll +4)
- C. Volunteer as judge (80%, roll +5)
- D. Order a takeaway (75%, roll +4, costs 15)

🎲 **11 +3 = 14** → **Mild success** (Intelligence, Stress +2, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> Your dish comes a respectable second, just behind Uncle Derek's potato salad, which is still a bit wet. Derek will mention it at every reunion forever.

**Effects:** Happiness +5, Social +3  
**Daily life:** Wages Money +26; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -11; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Intelligence -1  
**Now:** Happiness 96 · Health 100 · Fitness 55 · Intelligence 64 (-1) · Social 59 (+2) · Stress 17 · Money 670 (+11)

🏃 **Activities: Quiet drinks with friends** · 🎲 2 +4 = 6 → Mild failure  
> Everyone's tired and the conversation dies twice. You all go home early, pretending that was the plan.

**Effects:** Social -2, Stress +2

## Day 189 · Age 37 · The Proposal
`rel_proposal` · relationships · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- A. Hot-air balloon at sunrise (65%, roll +2, hard, costs 22)
- B. Ring in a slice of cake (70%, roll +3)
- C. Organise a flash mob (75%, roll +4, costs 15)
- **D. Not yet (90%, roll +7, easy)  ← chosen**
- E. 🎲 Let fate decide

🎲 **13 +7 = 20** → **High success** (Stress +2, Cautious +1, In high spirits +1, Easy option +3)

> You enjoy things as they are. A week later they bring you breakfast in bed, for no reason at all.

**Effects:** Stress -3, Happiness +2  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -11; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Intelligence -1, Fitness -1  
**Now:** Happiness 94 (-2) · Health 100 · Fitness 54 (-1) · Intelligence 63 (-1) · Social 56 (-1) · Stress 16 (-3) · Money 677 (+7)

🎂 *Birthday! Now 38.*

## Day 190 · Age 38 · The Reset Button
`time_reset_button` · time_travel · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

🐈‍⬛ *Omen: A black cat crossed the path (-1 to every roll)*

- A. Press it (80%, roll +5)
- **B. Press it twice, really fast (40%, roll -3, hard)  ← chosen**
- C. Unplug it (65%, roll +2)
- D. Sell it online (65%, roll +2)

🎲 **20 -3 = 17** → **Extreme success** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, Cautious -1, In high spirits +1, 🐈‍⬛ A black cat crossed the path -1, Hard option -3)

> Click-click. Reality hiccups and drops you into a parallel universe where you invested in something brilliant years ago. Your bank account is suddenly enormous.

**Effects:** Intelligence +22, Happiness +15, Money +2000  
**Daily life:** Wages Money +26; Clever at work Money +9; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -52; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Intelligence -2  
**Now:** Happiness 96 (+2) · Health 100 · Fitness 54 · Intelligence 83 (+20) · Social 55 (-1) · Stress 16 · Money 2652 (+1975)

🏆 **Money Bags**: Have 2000 money

## Day 191 · Age 38 · Your Future Is Now (Your Job)
`job_fortune_cookie_writer` · weird_jobs · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- A. Write genuinely wise fortunes (70%, roll +3)
- **B. Make the fortunes oddly specific (80%, roll +5)  ← chosen**
- C. Copy-paste 'Help, I'm trapped' (70%, roll +3)
- D. Hide a treasure map in them (75%, roll +4)
- E. 🎲 Let fate decide

🎲 **18 +5 = 23** → **High success** (Happiness +3, Fancy kitchen +1, Cheerful +1, In high spirits +1, capped at ±5)

> Against all odds, your fortunes start coming true. A man really does find a sandwich in his left shoe. You are hailed as a prophet and get a pay rise.

**Effects:** Happiness +10, Money +8, Social +5  
**Daily life:** Wages Money +26; Clever at work Money +9; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -51; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Intelligence -2  
**Now:** Happiness 96 · Health 100 · Fitness 54 · Intelligence 81 (-2) · Social 59 (+4) · Stress 16 · Money 2636 (-16)

## Day 192 · Age 38 · Snowed In (Literally)
`season_festive_snow_globe` · seasonal · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- **A. Shake your way out (80%, roll +5)  ← chosen**
- B. Befriend the tiny snowman (75%, roll +4)
- C. Wave for help (75%, roll +4)
- D. Enjoy the snow globe life (80%, roll +5)

🎲 **16 +5 = 21** → **High success** (Health +3, Gym membership +1, Spider powers +2, Very couch potato -2, In high spirits +1)

> You rock the globe until it tips over and the lid pops off. You tumble out onto the market cobbles, full-sized and only slightly glittery.

**Effects:** Happiness +7, Health +5  
**Daily life:** Wages Money +26; Clever at work Money +8; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -51; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Intelligence -2, Fitness -1  
**Now:** Happiness 96 · Health 100 · Fitness 53 (-1) · Intelligence 79 (-2) · Social 58 (-1) · Stress 16 · Money 2611 (-25)

🌱 *🔥 On a roll! 4 high successes in a row: +1 to every roll until the streak breaks.*

## Day 193 · Age 38 · The Great Reunion Cook-Off
`family_reunion_cookoff` · family_chaos · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- A. Cook your signature dish (75%, roll +4)
- **B. Sabotage the competition (80%, roll +5)  ← chosen**
- C. Volunteer as judge (80%, roll +5)
- D. Order a takeaway (80%, roll +5, costs 15)

🎲 **4 +5 = 9** → **Mild failure** (Intelligence, Social +1, Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2, On a roll (4 in a row) +1, In high spirits +1)

> You salt the wrong pan. Gran's trifle now tastes of the sea, nobody suspects a thing, and you have to eat three bowls to keep it that way.

**Effects:** Happiness -3, Money -4, Stress +2  
**Daily life:** Wages Money +26; Clever at work Money +8; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -50; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Intelligence -2  
**Now:** Happiness 90 (-6) · Health 100 · Fitness 53 · Intelligence 77 (-2) · Social 57 (-1) · Stress 18 (+2) · Money 2583 (-28)

🌱 *The winning streak is over.*

## Day 194 · Age 38 · The Volcano Wing Challenge
`food_chilli_contest` · food_disasters · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

🧂 *Omen: Somebody spilled the salt (-1 to every roll)*

- A. Eat all twelve wings (55%, roll +0, hard, ☠️ deadly)
- B. Smuggle in a pint of milk (65%, roll +2)
- C. Bribe the chef (75%, roll +4, costs 15)
- **D. Become the commentator (80%, roll +5)  ← chosen**

🎲 **15 +5 = 20** → **High success** (Social, Happiness +2, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Cheerful +1, In high spirits +1, 🧂 Somebody spilled the salt -1, capped at ±5)

> Your dramatic commentary is the highlight of the night. The pub hires you for next year.

**Effects:** Social +7, Happiness +7, Stress -3  
**Daily life:** Wages Money +26; Clever at work Money +7; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -50; Work Stress +1; Dating Happiness +1, Money -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Intelligence -2  
**Now:** Happiness 93 (+3) · Health 100 · Fitness 53 · Intelligence 75 (-2) · Social 63 (+6) · Stress 15 (-3) · Money 2558 (-25)

## Day 195 · Age 38 · The Proposal
`rel_proposal` · relationships · Sharing a flat, income 26/day, rent 5/day, Dating (Marley)

- A. Hot-air balloon at sunrise (65%, roll +2, hard, costs 22)
- **B. Ring in a slice of cake (75%, roll +4)  ← chosen**
- C. Organise a flash mob (75%, roll +4, costs 15)
- D. Not yet (90%, roll +7, easy)

🎲 **14 +4 = 18** → **High success** (Social +1, Online cult following +1, Second-hand car +1, In high spirits +1)

> They find the ring, scream, and say yes with a mouth full of sponge. Perfect.

**Effects:** Happiness +10, Social +5 · sets partner = married · follow-up `rel_wedding_day` on day 200  
**Daily life:** Wages Money +26; Clever at work Money +6; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -49; Work Stress +1; Married life Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -1, Intelligence -2, Fitness -1  
**Now:** Happiness 96 (+3) · Health 100 · Fitness 52 (-1) · Intelligence 73 (-2) · Social 66 (+3) · Stress 15 · Money 2534 (-24)
**Life change:** Sharing a flat, income 26/day, rent 5/day, Married (Marley)

## Day 196 · Age 38 · The Parrot Will See You Now
`job_parrot_interview` · weird_jobs · Sharing a flat, income 26/day, rent 5/day, Married (Marley)

💇 *Omen: A great hair day (+1 to every roll)*

- A. Answer every question seriously (75%, roll +4)
- **B. Squawk back at him (80%, roll +5)  ← chosen**
- C. Bribe him with a cracker (80%, roll +5)
- D. Ask who's interviewing who (80%, roll +5)

🎲 **5 +5 = 10** → **Mild success** (Social, Happiness +2, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Cheerful +1, In high spirits +1, 💇 A great hair day +1, capped at ±5)

> Your squawk impresses Mr Pickles, who hires you on the spot, but only as a part-time translator, paid partly in seeds.

**Effects:** Money +7, Social +3, Happiness +3  
**Daily life:** Wages Money +26; Clever at work Money +6; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -49; Work Stress +1; Married life Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -1, Intelligence -1  
**Now:** Happiness 95 (-1) · Health 100 · Fitness 52 · Intelligence 72 (-1) · Social 67 (+1) · Stress 15 · Money 2517 (-17)

🎂 *Birthday! Now 39.*

## Day 197 · Age 39 · Surprise!
`rel_surprise_twins` · relationships · Sharing a flat, income 26/day, rent 5/day, Married (Marley)

- A. Panic-buy everything (65%, roll +2, costs 22)
- **B. Read every parenting book (70%, roll +3)  ← chosen**
- C. Call in the grandparents (95%, roll +8, easy)
- D. Embrace the chaos (65%, roll +2, hard)
- E. 🎲 Let fate decide

🎲 **15 +3 = 18** → **High success** (Intelligence, Stress +2, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> You become an expert. Other parents ask you for advice. The twins sleep through the night by week three.

**Effects:** Intelligence +7, Stress -5  
**Daily life:** Wages Money +26; Clever at work Money +8; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -48; Work Stress +1; Married life Happiness +1; Raising the kids Money -2, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -1, Intelligence -2, Stress +1  
**Now:** Happiness 93 (-2) · Health 100 · Fitness 52 · Intelligence 77 (+5) · Social 65 (-2) · Stress 13 (-2) · Money 2494 (-23)
**Life change:** Sharing a flat, income 26/day, rent 5/day, Married (Marley), 2 children (Jesse, Billie)

🏃 **Activities: A big night out** · 🎲 4 +4 = 8 → Mild failure  
> The queue is long, the club is cold and the DJ only plays songs about tractors. You don't remember much after that, and you wake up worried.

**Effects:** Money -15, Happiness -2 · follow-up `night_out_morning_after` on day 199

## Day 198 · Age 39 · Replaced by a Goat
`work_laid_off` · work · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 2 children (Jesse, Billie)

- **A. Prove you're better than the goat (80%, roll +5)  ← chosen**
- B. Take the redundancy money (75%, roll +4)
- C. Befriend the goat (80%, roll +5)
- D. Start a rival goat business (50%, roll -1, hard)

🎲 **15 +5 = 20** → **High success** (Intelligence, Health +3, Course certificate +1, Gaming PC +1, Gym membership +1, Spider powers +2, Very easily bored -2, Very couch potato -2, In high spirits +1)

> You narrowly beat the goat. Bartleby is reassigned to the canteen, where he thrives.

**Effects:** Stress +7, Happiness +7  
**Daily life:** Wages Money +26; Clever at work Money +7; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -48; Work Stress +1; Married life Happiness +1; Raising the kids Money -2, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -1, Intelligence -2, Fitness -1  
**Now:** Happiness 95 (+4) · Health 100 · Fitness 51 (-1) · Intelligence 75 (-2) · Social 63 (-2) · Stress 22 (+9) · Money 2455 (-24)

## Day 199 · Age 39 · The Morning After
`night_out_morning_after` · friends · follow-up · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 2 children (Jesse, Billie)

🍀 *Omen: A four-leaf clover (+2 to every roll)*

- A. Piece the night together (80%, roll +5)
- B. Apologise to everyone (80%, roll +5)
- **C. Stay in bed all day (80%, roll +5)  ← chosen**
- D. 🎲 Let fate decide

🎲 **13 +5 = 18** → **High success** (Health +3, Gym membership +1, Spider powers +2, Very couch potato -2, In high spirits +1, 🍀 A four-leaf clover +2, capped at ±5)

> A long, lovely lie-in. By evening you feel human again and the cone looks almost decorative.

**Effects:** Stress -7, Health +3  
**Daily life:** Wages Money +26; Clever at work Money +6; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -47; Work Stress +1; Married life Happiness +1; Raising the kids Money -2, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Intelligence -2  
**Now:** Happiness 93 (-2) · Health 100 · Fitness 51 · Intelligence 73 (-2) · Social 62 (-1) · Stress 17 (-5) · Money 2431 (-24)

🏃 **Activities: Go for a run** · 🎲 6 +4 = 10 → Mild success  
> You run to the end of the road and walk back, but you did run. Technically.

**Effects:** Fitness +2, Happiness +2

## Day 200 · Age 39 · The Wedding Day
`rel_wedding_day` · relationships · follow-up · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 2 children (Jesse, Billie)

- A. Make the goat a guest (80%, roll +5)
- B. Buy a new cake in an hour (75%, roll +4, costs 22)
- **C. Elope right now (60%, roll +1, hard)  ← chosen**
- D. Let Grandma handle it (95%, roll +8, easy)

🎲 **8 +1 = 9** → **Mild failure** (Health, Stress +3, Gym membership +1, Spider powers +2, Very couch potato -2, Cautious -1, In high spirits +1, Hard option -3)

> You get as far as the motorway services before your grandmother rings. You turn back. Nobody says anything, which is worse.

**Effects:** Stress +2, Social -2  
**Daily life:** Wages Money +26; Clever at work Money +6; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -47; Work Stress +1; Married life Happiness +1; Raising the kids Money -2, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Intelligence -1  
**Now:** Happiness 93 (-2) · Health 100 · Fitness 53 · Intelligence 72 (-1) · Social 59 (-3) · Stress 21 (+4) · Money 2407 (-24)

## Day 201 · Age 39 · The Great Reunion Cook-Off
`family_reunion_cookoff` · family_chaos · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 2 children (Jesse, Billie)

- A. Cook your signature dish (70%, roll +3)
- B. Sabotage the competition (75%, roll +4)
- C. Volunteer as judge (80%, roll +5)
- **D. Order a takeaway (70%, roll +3, costs 15)  ← chosen**

🎲 **19 +3 = 22** → **High success** (Money, Stress +2, In high spirits +1)

> The judges declare it 'suspiciously consistent' but give you first place anyway. You will take this secret to the grave.

**Effects:** Money -15, Stress -7, Happiness +7  
**Daily life:** Wages Money +26; Clever at work Money +6; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -46; Work Stress +1; Married life Happiness +1; Raising the kids Money -2, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Intelligence -1, Fitness -1  
**Now:** Happiness 97 (+4) · Health 100 · Fitness 52 (-1) · Intelligence 71 (-1) · Social 58 (-1) · Stress 16 (-5) · Money 2369 (-38)

🏃 **Activities: Sign up for an evening course** · 🎲 17 +2 = 19 → High success  
> You sign up, buy a very serious notebook and love the first class. The exam is in a few days.

**Effects:** Money -22, Stress +5, Intelligence +7 · follow-up `course_exam` on day 206

## Day 202 · Age 39 · Mistaken for a Pro
`sport_mistaken_athlete` · sports_and_competitions · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 2 children (Jesse, Billie)

- **A. Play like your life depends on it (65%, roll +2, hard)  ← chosen**
- B. Become the goalkeeper (80%, roll +5)
- C. Fake an injury immediately (75%, roll +4)
- D. Sign the contract quickly (70%, roll +3)

🎲 **8 +2 = 10** → **Mild success** (Health, Happiness +3, Gym membership +1, Fancy kitchen +1, Spider powers +2, Cheerful +1, Very couch potato -2, Cautious -1, In high spirits +1, Hard option -3, capped at ±5)

> You score once, then spend the rest of the match looking for the ball. The team wins and you're carried round the pitch, slightly confused.

**Effects:** Stress +5, Happiness +7, Social +5 · sets personality = {"cheerful": 1, "curious": -2, "active": -1, "driven": 1, "daring": -1} · flags shaped_by_sport_mistaken_athlete  
**Daily life:** Wages Money +26; Clever at work Money +7; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -45; Work Stress +1; Married life Happiness +1; Raising the kids Money -2, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Intelligence -2  
**Now:** Happiness 97 · Health 100 · Fitness 52 · Intelligence 76 (-2) · Social 62 (+4) · Stress 28 (+7) · Money 2326 (-21)

🌱 *Personality: Very couch potato → Couch potato*

## Day 203 · Age 39 · The Body Double
`celeb_body_double` · celebrity_encounters · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 2 children (Jesse, Billie)

- A. Do the helicopter stunt (60%, roll +1, hard, ☠️ deadly)
- **B. Do his chat show interview (75%, roll +4)  ← chosen**
- C. Attend his family birthday (80%, roll +5)
- D. Turn it down (65%, roll +2)
- E. 🎲 Let fate decide

🎲 **18 +4 = 22** → **High success** (Social, Intelligence +1, Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> You invent a plot involving a time-travelling submarine. The audience loves it so much the studio rewrites the actual film to match.

**Effects:** Money +15, Social +7  
**Daily life:** Wages Money +26; Clever at work Money +7; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -45; Work Stress +1; Married life Happiness +1; Raising the kids Money -2, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -1, Intelligence -2  
**Now:** Happiness 94 (-3) · Health 100 · Fitness 52 · Intelligence 74 (-2) · Social 67 (+5) · Stress 30 (+2) · Money 2320 (-6)

🎂 *Birthday! Now 40.*

🏃 **Activities: A big night out** · 🎲 8 +4 = 12 → Mild success  
> A fun night, though your feet hurt from the new shoes and you lost your jacket. Worth it, mostly.

**Effects:** Money -15, Social +3, Happiness +2, Stress -2

## Day 204 · Age 40 · The Reset Button
`time_reset_button` · time_travel · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 2 children (Jesse, Billie)

- **A. Press it (80%, roll +5)  ← chosen**
- B. Press it twice, really fast (50%, roll -1, hard)
- C. Unplug it (65%, roll +2)
- D. Sell it online (75%, roll +4)

🎲 **10 +5 = 15** → **High success** (Happiness +3, Fancy kitchen +1, Cheerful +1, In high spirits +1, capped at ±5)

> Click. The morning rewinds ten minutes and you get to redo breakfast properly. You feel rested and cheerful.

**Effects:** Happiness +7, Stress -5  
**Daily life:** Wages Money +26; Clever at work Money +6; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -44; Work Stress +1; Married life Happiness +1; Raising the kids Money -2, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -1, Intelligence -2, Fitness -1  
**Now:** Happiness 97 (+1) · Health 100 · Fitness 51 (-1) · Intelligence 72 (-2) · Social 68 (-2) · Stress 25 (-3) · Money 2284 (-21)

🏃 **Activities: Study at the library** · 🎲 18 +2 = 20 → High success  
> A long, quiet afternoon of reading. You leave with a head full of facts and a strong desire to share them.

**Effects:** Intelligence +5, Stress -3

## Day 205 · Age 40 · The Great Cheese Chase
`sport_cheese_chase` · sports_and_competitions · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 2 children (Jesse, Billie)

- A. Sprint after the cheese (65%, roll +2, hard, ☠️ deadly)
- B. Roll down like a log (80%, roll +5)
- **C. Bring a snowboard (80%, roll +5)  ← chosen**
- D. Run the cheese betting stall (90%, roll +7, easy)

🎲 **18 +5 = 23** → **High success** (Intelligence, Health +3, Course certificate +1, Gaming PC +1, Gym membership +1, Spider powers +2, Very easily bored -2, Couch potato -1, In high spirits +1, capped at ±5)

> You carve down the hill in style, grab the cheese mid-air and land a perfect trick. The village changes the rules the next morning.

**Effects:** Social +10, Happiness +7 · sets personality = {"cheerful": 1, "curious": -2, "active": -1, "driven": 1, "daring": 0} · flags shaped_by_sport_cheese_chase  
**Daily life:** Wages Money +26; Clever at work Money +7; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -44; Work Stress +1; Married life Happiness +1; Raising the kids Money -2, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -3, Intelligence -2  
**Now:** Happiness 97 · Health 100 · Fitness 51 · Intelligence 75 (-2) · Social 74 (+6) · Stress 24 (+2) · Money 2264 (-20)

🌱 *Personality: Cautious → Balanced*

## Day 206 · Age 40 · Exam Night
`course_exam` · college · follow-up · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 2 children (Jesse, Billie)

- A. Revise all afternoon (70%, roll +3)
- **B. Wing it (80%, roll +5)  ← chosen**

🎲 **13 +5 = 18** → **High success** (Happiness +3, Fancy kitchen +1, Cheerful +1, In high spirits +1, capped at ±5)

> You bluff your way through with confidence and a bit of luck. You pass! The certificate is yours.

**Effects:** Happiness +5, Intelligence +5 · flags course_certificate  
**Daily life:** Wages Money +26; Clever at work Money +8; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -43; Work Stress +1; Married life Happiness +1; Raising the kids Money -2, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -2, Intelligence -2  
**Now:** Happiness 97 · Health 100 · Fitness 51 · Intelligence 78 (+3) · Social 71 (-3) · Stress 26 (+2) · Money 2246 (-18)

🌱 *🔥 On a roll! 4 high successes in a row: +1 to every roll until the streak breaks.*

🏃 **Activities: Study at the library** · 🎲 9 +4 = 13 → Mild success  
> You learn quite a lot, mostly about the man at the next table who reads with his lips moving.

**Effects:** Intelligence +2, Stress -1

## Day 207 · Age 40 · The Goose Remembers
`pet_goose_vendetta` · pets_and_animals · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 2 children (Jesse, Billie)

- **A. Offer a peace loaf (80%, roll +5)  ← chosen**
- B. Challenge it to a duel (65%, roll +2, hard, ☠️ deadly)
- C. Hire a goose lawyer (75%, roll +4, costs 15)
- D. Move to another town (75%, roll +4)
- E. 🎲 Let fate decide

🎲 **20 +5 = 25** → **Extreme success** (Social, Happiness +2, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Cheerful +1, On a roll (4 in a row) +1, In high spirits +1, capped at ±5)

> The goose accepts the loaf, returns your keys polished, and now escorts you to work every morning, hissing at anyone who looks at you funny.

**Effects:** Happiness +10, Stress -10  
**Daily life:** Wages Money +26; Clever at work Money +8; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -43; Work Stress +1; Married life Happiness +1; Raising the kids Money -2, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -2, Intelligence -2, Fitness -1  
**Now:** Happiness 97 · Health 100 · Fitness 50 (-1) · Intelligence 78 (-2) · Social 68 (-3) · Stress 17 (-8) · Money 2228 (-18)

## Day 208 · Age 40 · The Volcano Wing Challenge
`food_chilli_contest` · food_disasters · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 2 children (Jesse, Billie)

💥 *Omen: Every mirror in town broke at once (-4 to every roll)*

- A. Eat all twelve wings (45%, roll -2, hard, ☠️ deadly)
- B. Smuggle in a pint of milk (55%, roll +0)
- **C. Bribe the chef (60%, roll +1, costs 15)  ← chosen**
- D. Become the commentator (60%, roll +1)

🎲 **12 +1 = 13** → **Mild success** (Money, Social +2, Online cult following +1, Second-hand car +1, On a roll (5 in a row) +1, In high spirits +1, ⚡ 💥 Every mirror in town broke at once -4, capped at ±5)

> The chef gives you mild wings, but only six of them. You win on a technicality, and the board has an asterisk next to your name.

**Effects:** Money -15, Social +3, Stress -3  
**Daily life:** Wages Money +26; Clever at work Money +7; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -42; Work Stress +1; Married life Happiness +1; Raising the kids Money -2, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -2, Intelligence -2  
**Now:** Happiness 94 (-3) · Health 100 · Fitness 50 · Intelligence 76 (-2) · Social 68 · Stress 16 (-1) · Money 2195 (-33)

🌱 *The winning streak is over.*

🏃 **Activities: Study at the library** · 🎲 9 +3 = 12 → Mild success  
> You learn quite a lot, mostly about the man at the next table who reads with his lips moving.

**Effects:** Intelligence +2, Stress -1

## Day 209 · Age 40 · The Suspicious Inheritance
`family_suspicious_inheritance` · family_chaos · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 2 children (Jesse, Billie)

- **A. Accept everything (80%, roll +5)  ← chosen**
- B. Ask for a death certificate (70%, roll +3)
- C. Play the cursed accordion (65%, roll +2, hard)
- D. Just make him a cup of tea (75%, roll +4)

🎲 **19 +5 = 24** → **High success** (Happiness, Stress +3, Fancy kitchen +1, Cheerful +1, In high spirits +1, capped at ±5)

> The lighthouse is gorgeous and the Fish Council turn out to be a lovely book club. They waive the debt in exchange for you hosting Thursdays.

**Effects:** Money +15, Happiness +7  
**Daily life:** Wages Money +26; Clever at work Money +7; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -42; Work Stress +1; Married life Happiness +1; Raising the kids Money -2, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -1, Intelligence -2  
**Now:** Happiness 97 (+3) · Health 100 · Fitness 50 · Intelligence 76 (-2) · Social 66 (-2) · Stress 17 (+2) · Money 2192 (-3)

## Day 210 · Age 40 · The Mascot of Defeat
`job_failing_mascot` · weird_jobs · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 2 children (Jesse, Billie)

🐈‍⬛ *Omen: A black cat crossed the path (-1 to every roll)*

- A. Do an inspirational dance (80%, roll +5)
- **B. Start a fight with their mascot (80%, roll +5)  ← chosen**
- C. Secretly coach the team (65%, roll +2)
- D. Hide inside the costume (65%, roll +2)

🎲 **18 +5 = 23** → **High success** (Health +3, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1, 🐈‍⬛ A black cat crossed the path -1)

> After a dramatic slow-motion foam battle, the eagle surrenders. Your victory is the only win the club has had all season. They put your picture on the scarves.

**Effects:** Social +10, Happiness +7, Stress -5  
**Daily life:** Wages Money +26; Clever at work Money +7; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -42; Work Stress +1; Married life Happiness +1; Raising the kids Money -2, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -3, Intelligence -2, Stress +1  
**Now:** Happiness 97 · Health 100 · Fitness 50 · Intelligence 74 (-2) · Social 72 (+6) · Stress 15 (-2) · Money 2174 (-18)

🎂 *Birthday! Now 41.*

🏃 **Activities: Sign up for an evening course** · 🎲 5 +3 = 8 → Mild failure  
> You turn up to the wrong room and spend an evening in Advanced Bellringing. Too embarrassed to go back, you quietly drop out.

**Effects:** Money -22, Stress +5, Happiness -2

## Day 211 · Age 41 · The Oddly Specific Fortune Teller
`super_specific_fortune` · supernatural · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 2 children (Jesse, Billie)

🪆 *Omen: A cursed doll on the doorstep (-5 to every roll)*

- **A. Accept the sandwich (55%, roll +0)  ← chosen**
- B. Refuse the sandwich (45%, roll -2)
- C. Ask Zelda for more details (55%, roll +0)
- D. Become a fortune teller too (55%, roll +0)

🎲 **1 +0 = 1** → **Extreme failure** (Health, Happiness +3, Gym membership +1, Fancy kitchen +1, Spider powers +2, Cheerful +1, Couch potato -1, In high spirits +1, ⚡ 🪆 A cursed doll on the doorstep -5, capped at ±5)

> The sandwich is damp, the cucumber is warm, and Clive takes your bite as a contract. You now work weekends in his sandwich van, unpaid.

**Effects:** Happiness -7, Money -15  
**Daily life:** Wages Money +26; Clever at work Money +6; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -41; Work Stress +1; Married life Happiness +1; Raising the kids Money -2, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -2, Intelligence -2  
**Now:** Happiness 87 (-8) · Health 100 · Fitness 50 · Intelligence 72 (-2) · Social 69 (-3) · Stress 22 (+2) · Money 2119 (-33)

## Day 212 · Age 41 · Surprise!
`rel_surprise_twins` · relationships · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 2 children (Jesse, Billie)

- A. Panic-buy everything (65%, roll +2, costs 22)
- **B. Read every parenting book (70%, roll +3)  ← chosen**
- C. Call in the grandparents (90%, roll +7, easy)
- D. Embrace the chaos (65%, roll +2, hard)

🎲 **18 +3 = 21** → **High success** (Intelligence, Stress +2, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> You become an expert. Other parents ask you for advice. The twins sleep through the night by week three.

**Effects:** Intelligence +7, Stress -5  
**Daily life:** Wages Money +26; Clever at work Money +8; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -41; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -1, Intelligence -2  
**Now:** Happiness 86 (-1) · Health 100 · Fitness 50 · Intelligence 77 (+5) · Social 67 (-2) · Stress 19 (-3) · Money 2101 (-18)
**Life change:** Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

🏆 **Full House**: Have four children

🏃 **Activities: Quiet drinks with friends** · 🎲 13 +4 = 17 → High success  
> A lovely, easy evening with your favourite people. You feel properly caught up.

**Effects:** Social +5, Stress -5

## Day 213 · Age 41 · The New Neighbour
`friend_new_neighbour` · friends · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Bring round a welcome cake (75%, roll +4, costs 8)
- **B. Ask about the canoe (80%, roll +5)  ← chosen**
- C. Help them unpack (65%, roll +2, hard)
- D. Keep yourself to yourself (85%, roll +6, easy)

🎲 **8 +5 = 13** → **Mild success** (Intelligence, Social +2, Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> The story is great and you become best friends, but they now insist on canoeing every Sunday at 5 a.m. Rain or shine. Mostly rain.

**Effects:** Social +3, Intelligence +2 · flags best_friend  
**Daily life:** Wages Money +26; Clever at work Money +8; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -40; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -3, Intelligence -2  
**Now:** Happiness 85 (-1) · Health 100 · Fitness 50 · Intelligence 77 · Social 71 (-1) · Stress 16 (+2) · Money 2084 (-17)

## Day 214 · Age 41 · Everything, All at Once
`crisis_everything_at_once` · crisis · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

🌠 *Omen: A shooting star granted a wish (+5 to every roll)*

- A. Do all three at once (85%, roll +6, hard)
- B. Skip the wedding (95%, roll +9)
- **C. Send a lookalike to the audit (95%, roll +10)  ← chosen**
- D. Hide in a removal box (95%, roll +9)

🎲 **7 +10 = 17** → **High success** (Social +1, Best friend +1, Online cult following +1, Second-hand car +1, In high spirits +1, ⚡ 🌠 A shooting star granted a wish +5)

> Your lookalike nods, says 'yes, quite' a lot and walks out with a small refund. You make the wedding and the move.

**Effects:** Money +22, Stress -5  
**Daily life:** Wages Money +26; Clever at work Money +7; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -40; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -2, Intelligence -2, Stress +1  
**Now:** Happiness 84 (-1) · Health 100 · Fitness 50 · Intelligence 75 (-2) · Social 68 (-3) · Stress 14 (-2) · Money 2088 (+4)

## Day 215 · Age 41 · The Secret Gift Exchange
`season_festive_secret_gift` · seasonal · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- **A. Hunt down the perfect gift (80%, roll +5, costs 15)  ← chosen**
- B. Regift something from the cupboard (75%, roll +4)
- C. Make something by hand (80%, roll +5)
- D. Swap names with Casey (80%, roll +5)

🎲 **20 +5 = 25** → **Extreme success** (Intelligence, Social +1, Best friend +1, Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> You discover they secretly collect tiny ceramic owls and find a rare one in a charity shop. They open it, gasp and hug you for a full minute. You are now best friends.

**Effects:** Money -15, Social +15, Happiness +10  
**Daily life:** Wages Money +26; Clever at work Money +6; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -40; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -3, Intelligence -2  
**Now:** Happiness 92 (+8) · Health 100 · Fitness 50 · Intelligence 73 (-2) · Social 79 (+11) · Stress 16 (+2) · Money 2054 (-34)

## Day 216 · Age 41 · The Body Double
`celeb_body_double` · celebrity_encounters · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Do the helicopter stunt (65%, roll +2, hard, ☠️ deadly)
- B. Do his chat show interview (80%, roll +5)
- **C. Attend his family birthday (80%, roll +5)  ← chosen**
- D. Turn it down (75%, roll +4)
- E. 🎲 Let fate decide

🎲 **6 +5 = 11** → **Mild success** (Social, Happiness +2, Best friend +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Cheerful +1, In high spirits +1, capped at ±5)

> Gran loves you, but you have to lead the family conga for an hour. Your feet may never recover.

**Effects:** Happiness +5, Social +3, Stress -1  
**Daily life:** Wages Money +26; Clever at work Money +6; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -39; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -3, Intelligence -1  
**Now:** Happiness 94 (+2) · Health 100 · Fitness 50 · Intelligence 72 (-1) · Social 78 (-1) · Stress 17 (+1) · Money 2036 (-18)

## Day 217 · Age 41 · Grandma Goes Pro
`family_extreme_grandparent` · family_chaos · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

🍀 *Omen: A four-leaf clover (+2 to every roll)*

- A. Join her team (65%, roll +2, hard)
- B. Be her hype person (80%, roll +5)
- C. Stage an intervention (80%, roll +5)
- **D. Ask for a cut of her money (80%, roll +5)  ← chosen**

🎲 **19 +5 = 24** → **High success** (Social, Money +2, Best friend +1, Online cult following +1, Second-hand car +1, In high spirits +1, 🍀 A four-leaf clover +2, capped at ±5)

> Nana is so moved by your audacity that she gives you a generous cut and a signed headset.

**Effects:** Money +15, Happiness +5  
**Daily life:** Wages Money +26; Clever at work Money +6; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -39; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -3, Intelligence -1  
**Now:** Happiness 96 (+2) · Health 100 · Fitness 50 · Intelligence 71 (-1) · Social 74 (-4) · Stress 19 (+2) · Money 2033 (-3)

🎂 *Birthday! Now 42.*

## Day 218 · Age 42 · The Great Reunion Cook-Off
`family_reunion_cookoff` · family_chaos · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Cook your signature dish (75%, roll +4)
- **B. Sabotage the competition (80%, roll +5)  ← chosen**
- C. Volunteer as judge (80%, roll +5)
- D. Order a takeaway (80%, roll +5, costs 15)
- E. 🎲 Let fate decide

🎲 **13 +5 = 18** → **High success** (Intelligence, Social +2, Best friend +1, Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2, In high spirits +1, capped at ±5)

> Nobody suspects a thing. You win by default and carry the shame quietly, but also the trophy, quite loudly.

**Effects:** Happiness +7, Money +8, Stress -5  
**Daily life:** Wages Money +26; Clever at work Money +5; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -39; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -2, Intelligence -1  
**Now:** Happiness 97 (+1) · Health 100 · Fitness 50 · Intelligence 70 (-1) · Social 71 (-3) · Stress 16 (-3) · Money 2022 (-11)

## Day 219 · Age 42 · Your Teenager Hates You
`rel_kid_teenager` · relationships · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

💇 *Omen: A great hair day (+1 to every roll)*

- **A. Become the cool parent (65%, roll +2, hard)  ← chosen**
- B. Give them space (95%, roll +8, easy)
- C. Embarrass them on purpose (80%, roll +5)
- D. Family camping trip (80%, roll +5, costs 15)

🎲 **4 +2 = 6** → **Mild failure** (Social, Health +2, Best friend +1, Online cult following +1, Second-hand car +1, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1, 💇 A great hair day +1, Hard option -3, capped at ±5)

> You wobble off the skateboard in front of Jesse's friends. They're kind about it, which Jesse finds even more embarrassing.

**Effects:** Happiness -3, Health -1  
**Daily life:** Wages Money +26; Clever at work Money +5; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -39; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +1; Everyday life Happiness -5, Social -2, Intelligence -1  
**Now:** Happiness 92 (-5) · Health 100 · Fitness 50 · Intelligence 69 (-1) · Social 68 (-3) · Stress 18 (+2) · Money 2003 (-19)

## Day 220 · Age 42 · Mistaken for a Pro
`sport_mistaken_athlete` · sports_and_competitions · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Play like your life depends on it (65%, roll +2, hard)
- **B. Become the goalkeeper (80%, roll +5)  ← chosen**
- C. Fake an injury immediately (80%, roll +5)
- D. Sign the contract quickly (70%, roll +3)

🎲 **9 +5 = 14** → **Mild success** (Stress, Health +3, Best friend +1, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1, capped at ±5)

> You let in two, but save a last-minute penalty by falling over at the right moment. The team wins and the fans chant 'BIG STEVE'.

**Effects:** Social +5, Happiness +3  
**Daily life:** Wages Money +26; Clever at work Money +5; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -38; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -2, Intelligence -1  
**Now:** Happiness 93 (+1) · Health 100 · Fitness 50 · Intelligence 68 (-1) · Social 70 (+2) · Stress 20 (+2) · Money 1985 (-18)

## Day 221 · Age 42 · The Science Fair
`rel_kid_science_fair` · relationships · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Build the best volcano ever (65%, roll +2, hard, costs 15)
- **B. Let them do it themselves (95%, roll +8, easy)  ← chosen**
- C. Suggest a different project (65%, roll +2)
- D. Buy a volcano kit online (80%, roll +5, costs 15)
- E. 🎲 Let fate decide

🎲 **14 +8 = 22** → **High success** (Stress, Social +2, Best friend +2, Online cult following +1, Second-hand car +1, In high spirits +1, Easy option +3, capped at ±5)

> Their wobbly volcano gets a 'most creative' ribbon. They are prouder than you've ever seen them.

**Effects:** Happiness +5, Stress -3  
**Daily life:** Wages Money +26; Clever at work Money +5; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -38; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -1, Intelligence -1  
**Now:** Happiness 95 (+2) · Health 100 · Fitness 50 · Intelligence 67 (-1) · Social 68 (-2) · Stress 19 (-1) · Money 1967 (-18)

## Day 222 · Age 42 · The Starter Has Started
`food_sentient_sourdough` · food_disasters · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- **A. Bake it immediately (80%, roll +5)  ← chosen**
- B. Adopt it as family (80%, roll +5)
- C. Enter it in a talent show (80%, roll +5)
- D. Flee the kitchen (75%, roll +4)

🎲 **5 +5 = 10** → **Mild success** (Health, Intelligence +2, Course certificate +1, Gaming PC +1, Gym membership +1, Spider powers +2, Very easily bored -2, Couch potato -1, In high spirits +1)

> You get it into the oven, but only half of it. You have one magnificent loaf and a smaller, very angry starter living behind the bread bin.

**Effects:** Health +3, Happiness +3  
**Daily life:** Wages Money +26; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -37; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -1, Intelligence -1  
**Now:** Happiness 95 · Health 100 · Fitness 50 · Intelligence 66 (-1) · Social 66 (-2) · Stress 21 (+2) · Money 1949 (-18)

## Day 223 · Age 42 · The Hedge War
`neighbour_hedge_war` · neighbours · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Retaliate with topiary (80%, roll +5)
- B. Invite Clive round for tea (80%, roll +5)
- C. Escalate to the residents' committee (80%, roll +5)
- **D. Lean into it (80%, roll +5)  ← chosen**

🎲 **18 +5 = 23** → **High success** (Happiness, Stress +2, Best friend +1, Fancy kitchen +1, Cheerful +1, In high spirits +1, capped at ±5)

> You set up a selfie stand beside the hedge. People queue round the block. You make a tidy profit and Clive is furious.

**Effects:** Money +15, Happiness +7  
**Daily life:** Wages Money +26; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -37; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -1, Intelligence -1  
**Now:** Happiness 97 (+2) · Health 100 · Fitness 50 · Intelligence 65 (-1) · Social 64 (-2) · Stress 23 (+2) · Money 1946 (-3)

🏃 **Activities: Sign up for an evening course** · 🎲 2 +2 = 4 → High failure  
> You pay, then realise the course is in a language you don't speak. Which is the language it's teaching. You drop out.

**Effects:** Money -22, Stress +5, Happiness -5

## Day 224 · Age 42 · The Wrong Flight
`travel_wrong_flight` · travel_mishaps · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Pretend you meant to come (80%, roll +5)
- B. Learn Flumpanian on the spot (65%, roll +2)
- C. Demand a flight home (75%, roll +4, costs 38)
- **D. Run for Grand Duke (80%, roll +5)  ← chosen**

🎲 **7 +5 = 12** → **Mild success** (Social, Happiness +2, Best friend +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Cheerful +1, In high spirits +1, capped at ±5)

> You win, but only after a recount. The swan becomes your deputy and hisses at you through every meeting.

**Effects:** Stress +5, Happiness +5, Social +3, Money +4  
**Daily life:** Wages Money +26; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -37; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -1, Intelligence -1  
**Now:** Happiness 94 (+2) · Health 100 · Fitness 50 · Intelligence 64 (-1) · Social 65 (+1) · Stress 35 (+7) · Money 1910 (-14)

🎂 *Birthday! Now 43.*

🏃 **Activities: A big night out** · 🎲 13 +5 = 18 → High success  
> A brilliant night. You dance, you laugh, you sing badly and loudly, and you get home happy and very tired.

**Effects:** Money -15, Social +7, Happiness +5, Stress -5

## Day 225 · Age 43 · The Goose Remembers
`pet_goose_vendetta` · pets_and_animals · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- **A. Offer a peace loaf (80%, roll +5)  ← chosen**
- B. Challenge it to a duel (65%, roll +2, hard, ☠️ deadly)
- C. Hire a goose lawyer (70%, roll +3, costs 15)
- D. Move to another town (70%, roll +3)

🎲 **8 +5 = 13** → **Mild success** (Social, Happiness +2, Best friend +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Cheerful +1, In high spirits +1, capped at ±5)

> The goose takes the loaf and drops most of your keys, but keeps the car key as 'collateral'. Peace, of a sort.

**Effects:** Happiness +3, Stress -3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -36; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -2, Intelligence -1  
**Now:** Happiness 97 (-2) · Health 100 · Fitness 50 · Intelligence 63 (-1) · Social 69 (-3) · Stress 29 (-1) · Money 1874 (-21)

## Day 226 · Age 43 · The Cursed Car Boot Bargain
`super_car_boot_curse` · supernatural · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- **A. Sell it at the next car boot (80%, roll +5)  ← chosen**
- B. Hire an exorcist (75%, roll +4, costs 22)
- C. Befriend the clown (80%, roll +5)
- D. Read the small print (65%, roll +2)
- E. 🎲 Let fate decide

🎲 **11 +5 = 16** → **High success** (Social, Money +2, Best friend +1, Online cult following +1, Second-hand car +1, In high spirits +1, capped at ±5)

> A man buys it for £2, making you a 300% profit. You feel a little guilty, but mostly you feel like a business genius.

**Effects:** Money +8, Stress -7  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -36; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -1, Intelligence -1  
**Now:** Happiness 94 (-3) · Health 100 · Fitness 50 · Intelligence 62 (-1) · Social 67 (-2) · Stress 24 (-5) · Money 1861 (-13)

## Day 227 · Age 43 · The Great Reunion Cook-Off
`family_reunion_cookoff` · family_chaos · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

🕊️ *Omen: The pigeons bowed (+4 to every roll)*

- A. Cook your signature dish (90%, roll +7)
- **B. Sabotage the competition (95%, roll +9)  ← chosen**
- C. Volunteer as judge (95%, roll +9)
- D. Order a takeaway (95%, roll +8, costs 15)

🎲 **10 +9 = 19** → **High success** (Intelligence, Social +1, Best friend +1, Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2, In high spirits +1, ⚡ 🕊️ The pigeons bowed +4)

> Nobody suspects a thing. You win by default and carry the shame quietly, but also the trophy, quite loudly.

**Effects:** Happiness +7, Money +8, Stress -5  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -35; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -1, Intelligence -1  
**Now:** Happiness 97 (+3) · Health 100 · Fitness 50 · Intelligence 61 (-1) · Social 65 (-2) · Stress 21 (-3) · Money 1849 (-12)

## Day 228 · Age 43 · Mutiny on the Golden Years
`travel_pensioner_cruise` · travel_mishaps · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Join the mutiny (80%, roll +5)
- B. Lead a counter-mutiny (65%, roll +2, hard)
- C. Negotiate peace (70%, roll +3)
- **D. Hide in the sauna (80%, roll +5)  ← chosen**
- E. 🎲 Let fate decide

🎲 **3 +5 = 8** → **Mild failure** (Health +3, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1, capped at ±5)

> The captain spends the whole time talking about knots. Nautical knots. You leave a bit pink and very bored.

**Effects:** Stress +5, Health -2  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -35; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -6, Social -1, Intelligence -1  
**Now:** Happiness 94 (-3) · Health 100 · Fitness 50 · Intelligence 60 (-1) · Social 63 (-2) · Stress 28 (+7) · Money 1829 (-20)

## Day 229 · Age 43 · Snowed In (Literally)
`season_festive_snow_globe` · seasonal · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Shake your way out (80%, roll +5)
- B. Befriend the tiny snowman (80%, roll +5)
- C. Wave for help (80%, roll +5)
- **D. Enjoy the snow globe life (80%, roll +5)  ← chosen**
- E. 🎲 Let fate decide

🎲 **9 +5 = 14** → **Mild success** (Stress, Happiness +2, Best friend +1, Fancy kitchen +1, Cheerful +1, In high spirits +1, capped at ±5)

> It's peaceful in there, though the snow gets everywhere. You leave relaxed, but you're finding glitter in your ears until January.

**Effects:** Stress -5, Happiness +2  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -35; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6  
**Now:** Happiness 93 (-1) · Health 100 · Fitness 50 · Intelligence 60 · Social 62 (-1) · Stress 25 (-3) · Money 1809 (-20)

## Day 230 · Age 43 · The Very Nice Neighbour
`neighbour_too_friendly` · neighbours · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Confront him directly (80%, roll +5)
- B. Out-nice him (80%, roll +5)
- C. Investigate at night (80%, roll +5)
- **D. Just enjoy the casseroles (75%, roll +4)  ← chosen**

🎲 **1 +4 = 5** → **Extreme failure** (Stress +2, Best friend +1, In high spirits +1)

> You eat a casserole that turns out to have been meant for Barnaby's prize pig. It does not agree with you. Barnaby sends a get-well casserole.

**Effects:** Health -7, Happiness -7, Stress +5  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -34; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -4  
**Now:** Happiness 85 (-8) · Health 95 (-5) · Fitness 50 · Intelligence 60 · Social 61 (-1) · Stress 32 (+7) · Money 1790 (-19)

## Day 231 · Age 43 · Grandma Goes Pro
`family_extreme_grandparent` · family_chaos · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

🪞 *Omen: A mirror broke this morning (-2 to every roll)*

- A. Join her team (45%, roll -2, hard)
- B. Be her hype person (80%, roll +5)
- **C. Stage an intervention (70%, roll +3)  ← chosen**
- D. Ask for a cut of her money (75%, roll +4)
- E. 🎲 Let fate decide

🎲 **3 +3 = 6** → **Mild failure** (Social, Intelligence +1, Best friend +1, Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2, In high spirits +1, 🪞 A mirror broke this morning -2)

> Nana nods through the whole intervention, then reveals she was streaming it. The chat votes you 'most boring grandchild' by a landslide.

**Effects:** Stress +3, Social -2  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -34; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -4  
**Now:** Happiness 84 (-1) · Health 97 (+2) · Fitness 50 · Intelligence 60 · Social 58 (-3) · Stress 37 (+5) · Money 1771 (-19)

🎂 *Birthday! Now 44.*

🌱 *🌧️ In a slump: 2 failures in a row. -1 to every roll until something works.*

## Day 232 · Age 44 · The Lottery Ticket
`money_lottery_ticket` · money_madness · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- **A. Buy a lottery ticket (75%, roll +4, costs 8)  ← chosen**
- B. Buy a scratchcard instead (75%, roll +4, costs 8)
- C. Hand the found ticket to the stranger (75%, roll +4)
- D. Walk past and keep your money (65%, roll +2)

🎲 **19 +4 = 23** → **High success** (Happiness +2, Fancy kitchen +1, Cheerful +1, In a slump (2 in a row) -1, In high spirits +1)

> Four numbers come up! It's not the jackpot, but it's a tidy win, and you spend the evening practising your rich-person laugh.

**Effects:** Money -8, Happiness +5  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -33; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -4  
**Now:** Happiness 88 (+4) · Health 99 (+2) · Fitness 50 · Intelligence 60 · Social 57 (-1) · Stress 39 (+2) · Money 1745 (-26)

🌱 *The slump is over.*

## Day 233 · Age 44 · Everything, All at Once
`crisis_everything_at_once` · crisis · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

🪐 *Omen: Mercury is in retrograde (-1 to every roll)*

- A. Do all three at once (50%, roll -1, hard)
- B. Skip the wedding (65%, roll +2)
- **C. Send a lookalike to the audit (70%, roll +3)  ← chosen**
- D. Hide in a removal box (65%, roll +2)
- E. 🎲 Let fate decide

🎲 **11 +3 = 14** → **Mild success** (Best friend +1, Online cult following +1, Second-hand car +1, In high spirits +1, 🪐 Mercury is in retrograde -1)

> The auditor seems suspicious but lets it go. A small refund, half the stress. Your cousin wants a cut.

**Effects:** Money +11, Stress -2  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -33; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +1; Everyday life Happiness -4  
**Now:** Happiness 87 (-1) · Health 100 (+1) · Fitness 50 · Intelligence 60 · Social 56 (-1) · Stress 39 · Money 1738 (-7)

🏃 **Activities: Train with your membership** · 🎲 19 +1 = 20 → High success  
> You get your money's worth for once: a full session, a long shower and a smug walk home.

**Effects:** Fitness +7, Stress -5 · flags gym_regular

## Day 234 · Age 44 · You Are Not Kaz Moonbeam
`celeb_mistaken_pop_star` · celebrity_encounters · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- **A. Perform the show (80%, roll +5)  ← chosen**
- B. Mime and let backup do it (85%, roll +6, easy)
- C. Tell the truth (80%, roll +5)
- D. Swap places with the real Kaz (75%, roll +4)

🎲 **18 +5 = 23** → **High success** (Social, Happiness +1, Best friend +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Cheerful +1, In high spirits +1, capped at ±5)

> You belt out a song you're inventing on the spot called 'Baked Beans of Love'. The crowd goes wild. It tops the charts by Tuesday.

**Effects:** Stress +7, Happiness +10, Social +10, Money +8  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -33; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -1, Fitness -1  
**Now:** Happiness 94 (+7) · Health 100 · Fitness 56 (-1) · Intelligence 60 · Social 64 (+8) · Stress 43 (+9) · Money 1728 (-10)

## Day 235 · Age 44 · Mayor by Mistake
`admin_accidental_mayor` · bureaucracy · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Declare a village holiday (80%, roll +5)
- **B. Fix the village finances (65%, roll +2)  ← chosen**
- C. Make peace with Bramble (80%, roll +5)
- D. Resign immediately (65%, roll +2)

🎲 **11 +2 = 13** → **Mild success** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> You balance the budget, but only by selling the village's beloved weathervane. The villagers forgive you, slowly.

**Effects:** Stress +5, Intelligence +3, Money +7  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -33; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Intelligence -1, Stress -1  
**Now:** Happiness 92 (-2) · Health 100 · Fitness 56 · Intelligence 62 (+2) · Social 63 (-1) · Stress 49 (+6) · Money 1717 (-11)

## Day 236 · Age 44 · Your Teenager Hates You
`rel_kid_teenager` · relationships · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Become the cool parent (65%, roll +2, hard)
- B. Give them space (80%, roll +5, easy)
- C. Embarrass them on purpose (80%, roll +5)
- **D. Family camping trip (80%, roll +5, costs 15)  ← chosen**

🎲 **11 +5 = 16** → **High success** (Health, Social +2, Best friend +1, Online cult following +1, Second-hand car +1, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1, capped at ±5)

> After two days of sulking they catch their first fish and can't stop grinning. Best holiday ever.

**Effects:** Money -15, Happiness +7, Social +7  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -32; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -1, Intelligence -1, Stress -1  
**Now:** Happiness 96 (+4) · Health 100 · Fitness 56 · Intelligence 61 (-1) · Social 68 (+5) · Stress 50 (+1) · Money 1685 (-32)

## Day 237 · Age 44 · The Starter Has Started
`food_sentient_sourdough` · food_disasters · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

🍀 *Omen: A four-leaf clover (+2 to every roll)*

- A. Bake it immediately (80%, roll +5)
- B. Adopt it as family (80%, roll +5)
- **C. Enter it in a talent show (80%, roll +5)  ← chosen**
- D. Flee the kitchen (75%, roll +4)

🎲 **20 +5 = 25** → **Extreme success** (Social +1, Best friend +1, Online cult following +1, Second-hand car +1, In high spirits +1, 🍀 A four-leaf clover +2, capped at ±5)

> The starter does a stand-up set and an encore ballad. A talent scout signs you both on the spot, and the starter demands its own dressing room.

**Effects:** Money +22, Social +10  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -32; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -3, Intelligence -1, Stress -1, Fitness -1  
**Now:** Happiness 93 (-3) · Health 100 · Fitness 55 (-1) · Intelligence 60 (-1) · Social 74 (+6) · Stress 51 (+1) · Money 1690 (+5)

## Day 238 · Age 44 · Something Went Ping
`fitness_gym_injury` · fitness · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

🧂 *Omen: Somebody spilled the salt (-1 to every roll)*

- A. Rest it properly (80%, roll +5)
- **B. Train through the pain (75%, roll +4)  ← chosen**
- C. See a physio (80%, roll +5, costs 22)

🎲 **13 +4 = 17** → **High success** (Fitness, Health +2, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1, 🧂 Somebody spilled the salt -1)

> You grit your teeth and carry on. By the end of the week the ping has given up and gone.

**Effects:** Health -5, Fitness +5, Happiness +5 · flags -gym_regular  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -32; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -6, Social -2, Stress -1  
**Now:** Happiness 95 (+2) · Health 97 (-3) · Fitness 60 (+5) · Intelligence 60 · Social 71 (-3) · Stress 52 (+1) · Money 1673 (-17)

🎂 *Birthday! Now 45.*

## Day 239 · Age 45 · Grandma Goes Pro
`family_extreme_grandparent` · family_chaos · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Join her team (50%, roll -1, hard)
- **B. Be her hype person (80%, roll +5)  ← chosen**
- C. Stage an intervention (80%, roll +5)
- D. Ask for a cut of her money (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **9 +5 = 14** → **Mild success** (Social, Health +2, Best friend +1, Online cult following +1, Second-hand car +1, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1, capped at ±5)

> Your hype works and Nana wins, but you lose your voice in the first round. You spend the final doing very enthusiastic mime.

**Effects:** Social +5, Happiness +3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -31; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -6, Social -3, Stress -2  
**Now:** Happiness 95 · Health 99 (+2) · Fitness 60 · Intelligence 60 · Social 72 (+1) · Stress 52 · Money 1657 (-16)

## Day 240 · Age 45 · Snowed In (Literally)
`season_festive_snow_globe` · seasonal · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Shake your way out (80%, roll +5)
- **B. Befriend the tiny snowman (80%, roll +5)  ← chosen**
- C. Wave for help (80%, roll +5)
- D. Enjoy the snow globe life (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **7 +5 = 12** → **Mild success** (Social +1, Best friend +1, Online cult following +1, Second-hand car +1, In high spirits +1)

> The snowman knows the way out but insists you stay for a cup of snow first. You get home late, with a brain freeze and a friend.

**Effects:** Social +3, Happiness +3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -31; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +1; Everyday life Happiness -6, Social -3, Stress -2, Fitness -1  
**Now:** Happiness 95 · Health 100 (+1) · Fitness 59 (-1) · Intelligence 60 · Social 71 (-1) · Stress 52 · Money 1641 (-16)

🏃 **Activities: A big night out** · 🎲 10 +5 = 15 → High success  
> A brilliant night. You dance, you laugh, you sing badly and loudly, and you get home happy and very tired.

**Effects:** Money -15, Social +7, Happiness +5, Stress -5

## Day 241 · Age 45 · The Reset Button
`time_reset_button` · time_travel · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Press it (80%, roll +5)
- **B. Press it twice, really fast (50%, roll -1, hard)  ← chosen**
- C. Unplug it (65%, roll +2)
- D. Sell it online (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **18 -1 = 17** → **High success** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1, Hard option -3)

> Click-click. You relive yesterday with today's knowledge and ace every conversation. You feel like a genius.

**Effects:** Intelligence +15, Happiness +10  
**Daily life:** Wages Money +26; Clever at work Money +6; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -31; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -3, Intelligence -2, Stress -1  
**Now:** Happiness 97 (-3) · Health 100 · Fitness 59 · Intelligence 73 (+13) · Social 74 (-4) · Stress 48 (+1) · Money 1616 (-10)

## Day 242 · Age 45 · The Wrong Flight
`travel_wrong_flight` · travel_mishaps · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Pretend you meant to come (80%, roll +5)
- **B. Learn Flumpanian on the spot (70%, roll +3)  ← chosen**
- C. Demand a flight home (75%, roll +4, costs 38)
- D. Run for Grand Duke (80%, roll +5)

🎲 **2 +3 = 5** → **High failure** (Intelligence +2, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> You raise the wrong eyebrow and accidentally declare war on the neighbouring village. They accept. The war is fought entirely with soup.

**Effects:** Intelligence -7, Social -3  
**Daily life:** Wages Money +26; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -30; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -2, Intelligence -1, Stress -1  
**Now:** Happiness 94 (-3) · Health 100 · Fitness 59 · Intelligence 65 (-8) · Social 68 (-6) · Stress 49 (+1) · Money 1605 (-11)

## Day 243 · Age 45 · The Parking Ticket Incident
`admin_parking_ticket_incident` · bureaucracy · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Pay the fine and apologise (65%, roll +2, costs 38)
- B. Take it to the United Councils (80%, roll +5)
- **C. Declare your car independent (80%, roll +5)  ← chosen**
- D. Hide in the bakery (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **14 +5 = 19** → **High success** (Happiness, Social +2, Best friend +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Cheerful +1, In high spirits +1, capped at ±5)

> The Free Republic of Hatchbackia is recognised by two countries and a very enthusiastic seagull. As a sovereign nation, you are immune to parking fines forever.

**Effects:** Happiness +10, Social +7, Money +8  
**Daily life:** Wages Money +26; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -30; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -3, Intelligence -1, Stress -1, Fitness -1  
**Now:** Happiness 97 (+3) · Health 100 · Fitness 58 (-1) · Intelligence 64 (-1) · Social 71 (+3) · Stress 50 (+1) · Money 1602 (-3)

🏃 **Activities: A big night out** · 🎲 17 +5 = 22 → High success  
> A brilliant night. You dance, you laugh, you sing badly and loudly, and you get home happy and very tired.

**Effects:** Money -15, Social +7, Happiness +5, Stress -5

## Day 244 · Age 45 · The Sentient Toaster
`invent_sentient_toaster` · inventions · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

🐈‍⬛ *Omen: A black cat crossed the path (-1 to every roll)*

- A. Negotiate a fair contract (75%, roll +4)
- **B. Unplug it (80%, roll +5)  ← chosen**
- C. Put it on the internet (80%, roll +5)
- D. Teach it philosophy (60%, roll +1)

🎲 **8 +5 = 13** → **Mild success** (Health, Stress +2, Best friend +1, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1, 🐈‍⬛ A black cat crossed the path -1)

> Crumbles comes back calm and friendly, but now only toasts one side. It calls this 'balance'.

**Effects:** Stress -3, Health +2  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -30; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -3, Intelligence -1  
**Now:** Happiness 97 (-3) · Health 100 · Fitness 58 · Intelligence 63 (-1) · Social 74 (-4) · Stress 44 (-1) · Money 1572 (-15)

## Day 245 · Age 45 · The Great Reunion Cook-Off
`family_reunion_cookoff` · family_chaos · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Cook your signature dish (70%, roll +3)
- B. Sabotage the competition (80%, roll +5)
- **C. Volunteer as judge (80%, roll +5)  ← chosen**
- D. Order a takeaway (75%, roll +4, costs 15)

🎲 **15 +5 = 20** → **High success** (Health, Social +2, Best friend +1, Online cult following +1, Second-hand car +1, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1, capped at ±5)

> You eat 37 dishes, give everyone a diplomatic 'joint first place' and are hailed as the family's wisest member. Nobody remembers who won.

**Effects:** Social +10, Happiness +7, Health +3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -29; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -4, Intelligence -1  
**Now:** Happiness 97 · Health 100 · Fitness 58 · Intelligence 62 (-1) · Social 79 (+5) · Stress 46 (+2) · Money 1558 (-14)

🎂 *Birthday! Now 46.*

## Day 246 · Age 46 · The Sneeze Heard Round the World
`net_viral_sneeze` · internet_fame · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Become the Sneeze Person (65%, roll +2, hard)
- B. Sign with the cereal company (65%, roll +2)
- **C. Delete everything and hide (65%, roll +2)  ← chosen**
- D. Claim the fan did it (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **8 +2 = 10** → **Mild success** (Best friend +1, In high spirits +1)

> The internet mostly forgets you, but every few weeks someone at the bus stop says 'bless you' with a wink.

**Effects:** Stress -3, Happiness +2  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -29; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -3, Intelligence -1, Fitness -1  
**Now:** Happiness 96 (-1) · Health 100 · Fitness 57 (-1) · Intelligence 61 (-1) · Social 75 (-4) · Stress 45 (-1) · Money 1544 (-14)

🏃 **Activities: Go for a run** · 🎲 2 +5 = 7 → Mild failure  
> You get a stitch after four minutes and spend the rest of the run pretending to look at birds.

**Effects:** Happiness -2

## Day 247 · Age 46 · The Suspicious Inheritance
`family_suspicious_inheritance` · family_chaos · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- **A. Accept everything (80%, roll +5)  ← chosen**
- B. Ask for a death certificate (65%, roll +2)
- C. Play the cursed accordion (65%, roll +2, hard)
- D. Just make him a cup of tea (80%, roll +5)

🎲 **1 +5 = 6** → **Extreme failure** (Happiness, Stress +2, Best friend +1, Fancy kitchen +1, Cheerful +1, In high spirits +1, capped at ±5)

> The accordion plays itself, the lighthouse lamp spins you round the room and the Fish Council repossess your sofa. A herring now lives in your bath.

**Effects:** Money -15, Happiness -7  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -29; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -3, Intelligence -1, Stress -1  
**Now:** Happiness 86 (-8) · Health 100 · Fitness 57 · Intelligence 60 (-1) · Social 71 (-4) · Stress 46 (+1) · Money 1515 (-29)

## Day 248 · Age 46 · The Volcano Wing Challenge
`food_chilli_contest` · food_disasters · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Eat all twelve wings (65%, roll +2, hard, ☠️ deadly)
- B. Smuggle in a pint of milk (65%, roll +2)
- C. Bribe the chef (80%, roll +5, costs 15)
- **D. Become the commentator (80%, roll +5)  ← chosen**

🎲 **7 +5 = 12** → **Mild success** (Social, Happiness +2, Best friend +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Cheerful +1, In high spirits +1, capped at ±5)

> Your commentary goes down well, though you call the winner by the wrong name all night. They're too busy crying to correct you.

**Effects:** Social +3, Happiness +3, Stress -1  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -28; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -2, Stress -1  
**Now:** Happiness 88 (+2) · Health 100 · Fitness 57 · Intelligence 60 · Social 71 · Stress 46 · Money 1502 (-13)

## Day 249 · Age 46 · Too Rich to Function
`money_buy_volcano` · money_madness · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Buy the volcano (55%, roll +0, hard, costs 200, ☠️ deadly)
- B. Solid-gold hamster wheel (80%, roll +5, costs 120)
- **C. The face-shaped island (80%, roll +5, costs 250)  ← chosen**
- D. Give it all to a pigeon charity (80%, roll +5, costs 100)

🎲 **3 +5 = 8** → **Mild failure** (Money, Social +2, Best friend +1, Online cult following +1, Second-hand car +1, In high spirits +1, capped at ±5)

> The island arrives mirrored. It looks like you, but wrong, like a photo of you taken by a stranger. Visitors find it unsettling.

**Effects:** Money -250, Happiness -5, Social -3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -23; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -1, Stress -1, Fitness -1  
**Now:** Happiness 82 (-6) · Health 100 · Fitness 56 (-1) · Intelligence 60 · Social 66 (-5) · Stress 47 (+1) · Money 1244 (-258)

## Day 250 · Age 46 · The Group Chat Incident
`friend_group_chat` · friends · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

🥠 *Omen: An ominous fortune cookie (-1 to every roll)*

- A. Claim you were hacked (45%, roll -2, hard)
- B. Apologise in person (90%, roll +7, easy, costs 8)
- C. Double down (80%, roll +5, costs 8)
- **D. Throw your phone in a lake (60%, roll +1, costs 22)  ← chosen**

🎲 **20 +1 = 21** → **Extreme success** (Best friend +1, In high spirits +1, 🥠 An ominous fortune cookie -1)

> The phone skims seven times before sinking. Your week of silence is bliss, and by the time you buy a new one even Casey has forgotten the haircut.

**Effects:** Money -22, Stress -15  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -22; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3, Social -1  
**Now:** Happiness 82 · Health 100 · Fitness 56 · Intelligence 60 · Social 64 (-2) · Stress 34 (-13) · Money 1215 (-29)

🏃 **Activities: Sign up for an evening course** · 🎲 19 +2 = 21 → High success  
> You sign up, buy a very serious notebook and love the first class. The exam is in a few days.

**Effects:** Money -22, Stress +5, Intelligence +7 · follow-up `course_exam` on day 255

## Day 251 · Age 46 · The Great Cheese Chase
`sport_cheese_chase` · sports_and_competitions · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Sprint after the cheese (65%, roll +2, hard, ☠️ deadly)
- B. Roll down like a log (80%, roll +5)
- **C. Bring a snowboard (80%, roll +5)  ← chosen**
- D. Run the cheese betting stall (85%, roll +6, easy)
- E. 🎲 Let fate decide

🎲 **19 +5 = 24** → **High success** (Intelligence, Health +2, Course certificate +1, Gaming PC +1, Gym membership +1, Spider powers +2, Very easily bored -2, Couch potato -1, In high spirits +1)

> You carve down the hill in style, grab the cheese mid-air and land a perfect trick. The village changes the rules the next morning.

**Effects:** Social +10, Happiness +7  
**Daily life:** Wages Money +26; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -22; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -2, Intelligence -1  
**Now:** Happiness 88 (+6) · Health 100 · Fitness 56 · Intelligence 66 (-1) · Social 71 (+7) · Stress 41 (+2) · Money 1190 (-3)

## Day 252 · Age 46 · Mistaken for a Pro
`sport_mistaken_athlete` · sports_and_competitions · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

🪞 *Omen: A mirror broke this morning (-2 to every roll)*

- A. Play like your life depends on it (65%, roll +2, hard)
- B. Become the goalkeeper (75%, roll +4)
- C. Fake an injury immediately (70%, roll +3)
- **D. Sign the contract quickly (60%, roll +1)  ← chosen**

🎲 **20 +1 = 21** → **Extreme success** (Money, Intelligence +2, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1, 🪞 A mirror broke this morning -2)

> You sign a five-year deal, a boot deal and an image rights deal, then retire the next morning with a sore toe. The money is spectacular.

**Effects:** Money +33, Stress -7  
**Daily life:** Wages Money +26; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -23; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -2, Intelligence -1, Fitness -1  
**Now:** Happiness 87 (-1) · Health 100 · Fitness 55 (-1) · Intelligence 65 (-1) · Social 68 (-3) · Stress 36 (-5) · Money 1219 (+29)

🎂 *Birthday! Now 47.*

## Day 253 · Age 47 · Countdown Next Door
`neighbour_garden_rocket` · neighbours · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

🐈‍⬛ *Omen: A black cat crossed the path (-1 to every roll)*

- A. Become co-pilot (65%, roll +2, hard, ☠️ deadly)
- B. Run mission control (60%, roll +1)
- C. Sell tickets to the launch (80%, roll +5)
- **D. Report it to the council (65%, roll +2)  ← chosen**
- E. 🎲 Let fate decide

🎲 **19 +2 = 21** → **High success** (Intelligence, Stress +1, Best friend +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1, 🐈‍⬛ A black cat crossed the path -1)

> A council inspector arrives, examines the rocket and is so impressed he signs up as a passenger. You get a thank-you letter.

**Effects:** Stress -7, Money +8  
**Daily life:** Wages Money +26; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -23; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -1, Intelligence -1  
**Now:** Happiness 86 (-1) · Health 100 · Fitness 55 · Intelligence 64 (-1) · Social 66 (-2) · Stress 31 (-5) · Money 1223 (+4)

🌱 *🔥 On a roll! 4 high successes in a row: +1 to every roll until the streak breaks.*

## Day 254 · Age 47 · The Great Reunion Cook-Off
`family_reunion_cookoff` · family_chaos · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Cook your signature dish (75%, roll +4)
- B. Sabotage the competition (80%, roll +5)
- **C. Volunteer as judge (80%, roll +5)  ← chosen**
- D. Order a takeaway (80%, roll +5, costs 15)

🎲 **17 +5 = 22** → **High success** (Health, Social +2, Best friend +1, Online cult following +1, Second-hand car +1, Gym membership +1, Spider powers +2, Couch potato -1, On a roll (4 in a row) +1, In high spirits +1, capped at ±5)

> You eat 37 dishes, give everyone a diplomatic 'joint first place' and are hailed as the family's wisest member. Nobody remembers who won.

**Effects:** Social +10, Happiness +7, Health +3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -22; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -3, Intelligence -1  
**Now:** Happiness 91 (+5) · Health 100 · Fitness 55 · Intelligence 63 (-1) · Social 72 (+6) · Stress 33 (+2) · Money 1216 (-7)

## Day 255 · Age 47 · Exam Night
`course_exam` · college · follow-up · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Revise all afternoon (70%, roll +3)
- **B. Wing it (80%, roll +5)  ← chosen**
- C. 🎲 Let fate decide

🎲 **10 +5 = 15** → **High success** (Happiness +3, Fancy kitchen +1, Cheerful +1, On a roll (5 in a row) +1, In high spirits +1, capped at ±5)

> You bluff your way through with confidence and a bit of luck. You pass! The certificate is yours.

**Effects:** Happiness +5, Intelligence +5 · flags course_certificate  
**Daily life:** Wages Money +26; Clever at work Money +5; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -22; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -2, Intelligence -1, Fitness -1  
**Now:** Happiness 93 (+2) · Health 100 · Fitness 54 (-1) · Intelligence 67 (+4) · Social 69 (-3) · Stress 35 (+2) · Money 1214 (-2)

## Day 256 · Age 47 · Too Rich to Function
`money_buy_volcano` · money_madness · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Buy the volcano (60%, roll +1, hard, costs 200, ☠️ deadly)
- B. Solid-gold hamster wheel (80%, roll +5, costs 120)
- **C. The face-shaped island (80%, roll +5, costs 250)  ← chosen**
- D. Give it all to a pigeon charity (80%, roll +5, costs 100)

🎲 **8 +5 = 13** → **Mild success** (Money, Social +2, Best friend +1, Online cult following +1, Second-hand car +1, On a roll (6 in a row) +1, In high spirits +1, capped at ±5)

> The island is a perfect likeness, except one ear that is slowly sinking. Tourists still visit, mostly to watch it go.

**Effects:** Money -250, Happiness +5, Social +3  
**Daily life:** Wages Money +26; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -17; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -2, Intelligence -1  
**Now:** Happiness 95 (+2) · Health 100 · Fitness 54 · Intelligence 66 (-1) · Social 69 · Stress 37 (+2) · Money 966 (-248)

🌱 *The winning streak is over.*

## Day 257 · Age 47 · The Sneeze Heard Round the World
`net_viral_sneeze` · internet_fame · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Become the Sneeze Person (65%, roll +2, hard)
- **B. Sign with the cereal company (65%, roll +2)  ← chosen**
- C. Delete everything and hide (70%, roll +3)
- D. Claim the fan did it (80%, roll +5)

🎲 **13 +2 = 15** → **High success** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> You star in an advert for Crunch Comets, sneezing a perfect spoonful into a bowl. The cheque is enormous.

**Effects:** Money +22, Stress -5  
**Daily life:** Wages Money +26; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -18; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -1, Intelligence -1  
**Now:** Happiness 93 (-2) · Health 100 · Fitness 54 · Intelligence 65 (-1) · Social 67 (-2) · Stress 34 (-3) · Money 989 (+23)

## Day 258 · Age 47 · The Reset Button
`time_reset_button` · time_travel · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- **A. Press it (80%, roll +5)  ← chosen**
- B. Press it twice, really fast (50%, roll -1, hard)
- C. Unplug it (70%, roll +3)
- D. Sell it online (80%, roll +5)

🎲 **9 +5 = 14** → **Mild success** (Happiness +3, Fancy kitchen +1, Cheerful +1, In high spirits +1, capped at ±5)

> Click. Only the kettle resets. It boils again. Still, it's a nice cup of tea.

**Effects:** Happiness +3, Stress -2  
**Daily life:** Wages Money +26; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -18; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -1, Intelligence -1, Fitness -1  
**Now:** Happiness 93 · Health 100 · Fitness 53 (-1) · Intelligence 64 (-1) · Social 65 (-2) · Stress 34 · Money 990 (+1)

## Day 259 · Age 47 · Officially Deceased
`admin_legally_dead` · bureaucracy · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Fill out Form D-47 (Undeath) (70%, roll +3, costs 8)
- B. Attend your own funeral (80%, roll +5)
- **C. Haunt the clerk (80%, roll +5)  ← chosen**
- D. Enjoy being dead (70%, roll +3)

🎲 **10 +5 = 15** → **High success** (Happiness, Health +3, Gym membership +1, Fancy kitchen +1, Spider powers +2, Cheerful +1, Couch potato -1, In high spirits +1, capped at ±5)

> After three days of rattling chains outside his window, the clerk restores your status and begs you to 'go into the light'. You go into the light. It's the café across the road.

**Effects:** Happiness +10, Stress -5  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -18; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -1, Intelligence -1  
**Now:** Happiness 97 (+4) · Health 100 · Fitness 53 · Intelligence 63 (-1) · Social 63 (-2) · Stress 31 (-3) · Money 987 (-3)

🎂 *Birthday! Now 48.*

## Day 260 · Age 48 · The Volcano Wing Challenge
`food_chilli_contest` · food_disasters · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

🐦 *Omen: A bird pooed on your head (+1 to every roll)*

- A. Eat all twelve wings (65%, roll +2, hard, ☠️ deadly)
- **B. Smuggle in a pint of milk (70%, roll +3)  ← chosen**
- C. Bribe the chef (80%, roll +5, costs 15)
- D. Become the commentator (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **11 +3 = 14** → **Mild success** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1, 🐦 A bird pooed on your head +1)

> The milk works, but you finish a distant fifth with a faint white moustache. Several people ask if you're all right.

**Effects:** Social +3, Happiness +3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -18; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -1, Intelligence -1  
**Now:** Happiness 97 · Health 100 · Fitness 53 · Intelligence 62 (-1) · Social 64 (+1) · Stress 33 (+2) · Money 984 (-3)

## Day 261 · Age 48 · The Great Reunion Cook-Off
`family_reunion_cookoff` · family_chaos · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Cook your signature dish (70%, roll +3)
- B. Sabotage the competition (80%, roll +5)
- **C. Volunteer as judge (80%, roll +5)  ← chosen**
- D. Order a takeaway (75%, roll +4, costs 15)

🎲 **14 +5 = 19** → **High success** (Health, Social +2, Best friend +1, Online cult following +1, Second-hand car +1, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1, capped at ±5)

> You eat 37 dishes, give everyone a diplomatic 'joint first place' and are hailed as the family's wisest member. Nobody remembers who won.

**Effects:** Social +10, Happiness +7, Health +3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -18; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -2, Intelligence -1, Fitness -1  
**Now:** Happiness 97 · Health 100 · Fitness 52 (-1) · Intelligence 61 (-1) · Social 71 (+7) · Stress 35 (+2) · Money 981 (-3)

## Day 262 · Age 48 · The Pigeon-Racing Scandal
`sport_pigeon_scandal` · sports_and_competitions · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Interrogate Sir Flapsworth (70%, roll +3)
- **B. Go undercover as a pigeon (80%, roll +5)  ← chosen**
- C. Ride the bus yourself (65%, roll +2)
- D. Accept the bribe (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **17 +5 = 22** → **High success** (Social, Health +2, Best friend +1, Online cult following +1, Second-hand car +1, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1, capped at ±5)

> The flock accepts you as one of their own. You uncover a vast bus-pass forgery ring and become a local legend.

**Effects:** Happiness +10, Social +7  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -18; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -3, Intelligence -1  
**Now:** Happiness 97 · Health 100 · Fitness 52 · Intelligence 60 (-1) · Social 74 (+3) · Stress 37 (+2) · Money 978 (-3)

## Day 263 · Age 48 · A Lifetime Supply of Spoons
`money_lifetime_supply` · money_madness · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

🪐 *Omen: Mercury is in retrograde (-1 to every roll)*

- A. Sell them online (75%, roll +4)
- B. Build a spoon fortress (75%, roll +4)
- C. Become a spoon musician (80%, roll +5)
- **D. Demand they take them back (80%, roll +5)  ← chosen**

🎲 **3 +5 = 8** → **Mild failure** (Social, Stress +1, Best friend +2, Online cult following +1, Second-hand car +1, In high spirits +1, 🪐 Mercury is in retrograde -1)

> They promise to collect the spoons, eventually. A lorry turns up eight months later and takes your garden furniture by mistake.

**Effects:** Money -4, Stress +3  
**Daily life:** Wages Money +26; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -17; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -2  
**Now:** Happiness 94 (-3) · Health 100 · Fitness 52 · Intelligence 60 · Social 71 (-3) · Stress 42 (+5) · Money 972 (-6)

🏃 **Activities: Sign up for an evening course** · 🎲 20 +2 = 22 → Extreme success  
> You turn out to be a natural. The tutor uses your work as the example, and the exam is in a few days.

**Effects:** Money -22, Stress +5, Intelligence +10 · follow-up `course_exam` on day 268

## Day 264 · Age 48 · The Glowing Mushroom
`food_mystery_mushroom` · food_disasters · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Eat the whole thing (80%, roll +5)
- **B. Just give it a little lick (95%, roll +8, easy)  ← chosen**
- C. Sell it to a fancy restaurant (80%, roll +5)
- D. Put it back and walk away (65%, roll +2)

🎲 **8 +8 = 16** → **High success** (Health +3, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1, Easy option +3, capped at ±5)

> It fizzes on your tongue like sherbet and you feel clever and cheerful for the rest of the day.

**Effects:** Happiness +3, Intelligence +3  
**Daily life:** Wages Money +26; Clever at work Money +6; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -17; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -6, Social -2, Intelligence -1, Stress -1, Fitness -1  
**Now:** Happiness 94 · Health 100 · Fitness 51 (-1) · Intelligence 72 (+2) · Social 68 (-3) · Stress 48 (+1) · Money 954 (+4)

## Day 265 · Age 48 · The Worst Ghost in Britain
`ghost_bad_haunter` · supernatural · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Give him haunting lessons (80%, roll +5)
- B. Pretend to be terrified (80%, roll +5)
- **C. Charge tourists to see him (80%, roll +5)  ← chosen**
- D. Introduce him to a dating app (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **12 +5 = 17** → **High success** (Social, Money +2, Best friend +1, Online cult following +1, Second-hand car +1, In high spirits +1, capped at ±5)

> "Gerald's Gentle Haunting Experience" becomes a hit with families. He signs autographs in fog on the bathroom mirror and you rake it in.

**Effects:** Money +15, Social +5  
**Daily life:** Wages Money +26; Clever at work Money +6; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -17; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -2, Intelligence -1, Stress -1  
**Now:** Happiness 92 (-2) · Health 100 · Fitness 51 · Intelligence 71 (-1) · Social 70 (+2) · Stress 49 (+1) · Money 973 (+19)

## Day 266 · Age 48 · The Very Nice Neighbour
`neighbour_too_friendly` · neighbours · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Confront him directly (80%, roll +5)
- **B. Out-nice him (80%, roll +5)  ← chosen**
- C. Investigate at night (80%, roll +5)
- D. Just enjoy the casseroles (65%, roll +2)
- E. 🎲 Let fate decide

🎲 **1 +5 = 6** → **Extreme failure** (Social, Happiness +2, Best friend +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Cheerful +1, In high spirits +1, capped at ±5)

> The niceness spirals. While you're at the shops, Barnaby renovates your entire home into a shrine to you. You still can't find the kettle.

**Effects:** Social -10, Happiness -7  
**Daily life:** Wages Money +26; Clever at work Money +5; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -18; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Intelligence -1, Stress -1  
**Now:** Happiness 84 (-8) · Health 100 · Fitness 51 · Intelligence 70 (-1) · Social 59 (-11) · Stress 50 (+1) · Money 975 (+2)

🎂 *Birthday! Now 49.*

🌱 *Personality: Cheerful → Very cheerful*

## Day 267 · Age 49 · The Accidental Parade
`travel_accidental_parade` · travel_mishaps · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Wave like royalty (80%, roll +5)
- B. Do a dance routine (80%, roll +5)
- C. Quietly slip away (70%, roll +3)
- **D. Sell the sash online (70%, roll +3)  ← chosen**
- E. 🎲 Let fate decide

🎲 **11 +3 = 14** → **Mild success** (Money, Intelligence +2, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> The sash sells for a modest sum to a collector who thinks it's from a different festival. You don't correct them.

**Effects:** Money +7, Happiness +2  
**Daily life:** Wages Money +26; Clever at work Money +5; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -18; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3, Intelligence -1, Stress -2, Fitness -1  
**Now:** Happiness 86 (+2) · Health 100 · Fitness 50 (-1) · Intelligence 69 (-1) · Social 58 (-1) · Stress 50 · Money 984 (+9)

## Day 268 · Age 49 · Exam Night
`course_exam` · college · follow-up · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Revise all afternoon (65%, roll +2)
- **B. Wing it (80%, roll +5)  ← chosen**

🎲 **14 +5 = 19** → **High success** (Happiness +2, Fancy kitchen +1, Very cheerful +2, In high spirits +1, capped at ±5)

> You bluff your way through with confidence and a bit of luck. You pass! The certificate is yours.

**Effects:** Happiness +5, Intelligence +5 · flags course_certificate  
**Daily life:** Wages Money +26; Clever at work Money +6; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -18; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Intelligence -2, Stress -2  
**Now:** Happiness 90 (+4) · Health 100 · Fitness 50 · Intelligence 72 (+3) · Social 57 (-1) · Stress 50 · Money 987 (+3)

🏃 **Activities: Go for a run** · 🎲 4 +5 = 9 → Mild failure  
> You get a stitch after four minutes and spend the rest of the run pretending to look at birds.

**Effects:** Happiness -2

## Day 269 · Age 49 · Countdown Next Door
`neighbour_garden_rocket` · neighbours · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Become co-pilot (65%, roll +2, hard, ☠️ deadly)
- B. Run mission control (65%, roll +2)
- C. Sell tickets to the launch (80%, roll +5)
- **D. Report it to the council (70%, roll +3)  ← chosen**
- E. 🎲 Let fate decide

🎲 **9 +3 = 12** → **Mild success** (Intelligence, Stress +1, Best friend +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> The council approves the launch on condition you stand next to it holding a fire extinguisher. You do. It's quite relaxing.

**Effects:** Stress -3, Money +4  
**Daily life:** Wages Money +26; Clever at work Money +6; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -18; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3, Intelligence -1, Stress -1  
**Now:** Happiness 88 · Health 100 · Fitness 50 · Intelligence 71 (-1) · Social 56 (-1) · Stress 48 (-2) · Money 994 (+7)

🏃 **Activities: A big night out** · 🎲 17 +4 = 21 → High success  
> A brilliant night. You dance, you laugh, you sing badly and loudly, and you get home happy and very tired.

**Effects:** Money -15, Social +7, Happiness +5, Stress -5

## Day 270 · Age 49 · The Very Nice Neighbour
`neighbour_too_friendly` · neighbours · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Confront him directly (80%, roll +5)
- **B. Out-nice him (80%, roll +5)  ← chosen**
- C. Investigate at night (80%, roll +5)
- D. Just enjoy the casseroles (65%, roll +2)

🎲 **5 +5 = 10** → **Mild success** (Social, Happiness +2, Best friend +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Very cheerful +2, In high spirits +1, capped at ±5)

> The street warms up, but Barnaby keeps winning. Every cake you bake comes back as two cakes and a card. Lovely, if exhausting.

**Effects:** Social +5, Happiness +3  
**Daily life:** Wages Money +26; Clever at work Money +5; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -18; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -1, Intelligence -1, Stress -1  
**Now:** Happiness 94 (+1) · Health 100 · Fitness 50 · Intelligence 70 (-1) · Social 66 (+3) · Stress 44 (+1) · Money 981 (+2)

## Day 271 · Age 49 · The Suspicious Inheritance
`family_suspicious_inheritance` · family_chaos · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- **A. Accept everything (80%, roll +5)  ← chosen**
- B. Ask for a death certificate (65%, roll +2)
- C. Play the cursed accordion (65%, roll +2, hard)
- D. Just make him a cup of tea (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **14 +5 = 19** → **High success** (Happiness, Stress +2, Best friend +1, Fancy kitchen +1, Very cheerful +2, In high spirits +1, capped at ±5)

> The lighthouse is gorgeous and the Fish Council turn out to be a lovely book club. They waive the debt in exchange for you hosting Thursdays.

**Effects:** Money +15, Happiness +7  
**Daily life:** Wages Money +26; Clever at work Money +5; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -18; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -1, Intelligence -1, Stress -1  
**Now:** Happiness 98 (+4) · Health 100 · Fitness 50 · Intelligence 69 (-1) · Social 64 (-2) · Stress 45 (+1) · Money 998 (+17)

🏃 **Activities: Sign up for an evening course** · 🎲 2 +2 = 4 → High failure  
> You pay, then realise the course is in a language you don't speak. Which is the language it's teaching. You drop out.

**Effects:** Money -22, Stress +5, Happiness -5

## Day 272 · Age 49 · The Science Fair
`rel_kid_science_fair` · relationships · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Build the best volcano ever (65%, roll +2, hard, costs 15)
- B. Let them do it themselves (95%, roll +8, easy)
- **C. Suggest a different project (65%, roll +2)  ← chosen**
- D. Buy a volcano kit online (80%, roll +5, costs 15)

🎲 **1 +2 = 3** → **Extreme failure** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> The robot escapes the hall, makes toast for half the town, and is last seen heading for the motorway. The council writes to you.

**Effects:** Stress +7, Social -7  
**Daily life:** Wages Money +26; Clever at work Money +5; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -18; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Intelligence -1, Stress -3  
**Now:** Happiness 92 (-1) · Health 100 · Fitness 50 · Intelligence 68 (-1) · Social 56 (-8) · Stress 56 (+6) · Money 978 (+2)

## Day 273 · Age 49 · The Glowing Mushroom
`food_mystery_mushroom` · food_disasters · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Eat the whole thing (80%, roll +5)
- B. Just give it a little lick (95%, roll +8, easy)
- **C. Sell it to a fancy restaurant (75%, roll +4)  ← chosen**
- D. Put it back and walk away (65%, roll +2)

🎲 **8 +4 = 12** → **Mild success** (Best friend +1, Online cult following +1, Second-hand car +1, In high spirits +1)

> The chef pays a fair price but insists on calling you 'Mushroom Person'. Half the fame, half the cash.

**Effects:** Money +11, Social +2  
**Daily life:** Wages Money +26; Clever at work Money +5; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -18; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Intelligence -1, Stress -3  
**Now:** Happiness 91 (-1) · Health 100 · Fitness 50 · Intelligence 67 (-1) · Social 57 (+1) · Stress 55 (-1) · Money 991 (+13)

🎂 *Birthday! Now 50.*

🏃 **Activities: A big night out** · 🎲 15 +4 = 19 → High success  
> A brilliant night. You dance, you laugh, you sing badly and loudly, and you get home happy and very tired.

**Effects:** Money -15, Social +7, Happiness +5, Stress -5

## Day 274 · Age 50 · The Body Double
`celeb_body_double` · celebrity_encounters · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Do the helicopter stunt (65%, roll +2, hard, ☠️ deadly)
- B. Do his chat show interview (80%, roll +5)
- **C. Attend his family birthday (80%, roll +5)  ← chosen**
- D. Turn it down (65%, roll +2)

🎲 **14 +5 = 19** → **High success** (Social, Happiness +2, Best friend +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Very cheerful +2, In high spirits +1, capped at ±5)

> Gran adores you and says you're 'much nicer than usual'. You leave with three slices of cake and an invitation to Christmas.

**Effects:** Happiness +10, Social +7, Stress -3  
**Daily life:** Wages Money +26; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -18; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -2, Intelligence -1, Stress -1  
**Now:** Happiness 98 (+2) · Health 100 · Fitness 50 · Intelligence 66 (-1) · Social 68 (+4) · Stress 48 (-2) · Money 977 (+1)

## Day 275 · Age 50 · Grandma Goes Pro
`family_extreme_grandparent` · family_chaos · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Join her team (55%, roll +0, hard)
- **B. Be her hype person (80%, roll +5)  ← chosen**
- C. Stage an intervention (80%, roll +5)
- D. Ask for a cut of her money (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **7 +5 = 12** → **Mild success** (Social, Health +2, Best friend +1, Online cult following +1, Second-hand car +1, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1, capped at ±5)

> Your hype works and Nana wins, but you lose your voice in the first round. You spend the final doing very enthusiastic mime.

**Effects:** Social +5, Happiness +3  
**Daily life:** Wages Money +26; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -18; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -2, Intelligence -1, Stress -1  
**Now:** Happiness 98 · Health 100 · Fitness 50 · Intelligence 65 (-1) · Social 70 (+2) · Stress 49 (+1) · Money 978 (+1)

## Day 276 · Age 50 · You Are Not Kaz Moonbeam
`celeb_mistaken_pop_star` · celebrity_encounters · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Perform the show (80%, roll +5)
- B. Mime and let backup do it (80%, roll +5, easy)
- **C. Tell the truth (80%, roll +5)  ← chosen**
- D. Swap places with the real Kaz (80%, roll +5)

🎲 **5 +5 = 10** → **Mild success** (Intelligence, Social +1, Best friend +1, Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> They believe you, but still make you sign 200 autographs first. You sign every one of them 'Not Kaz'.

**Effects:** Happiness +3, Social +2  
**Daily life:** Wages Money +26; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -18; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -2, Intelligence -1, Stress -2  
**Now:** Happiness 98 · Health 100 · Fitness 50 · Intelligence 64 (-1) · Social 69 (-1) · Stress 49 · Money 979 (+1)

🏃 **Activities: Quiet drinks with friends** · 🎲 10 +5 = 15 → High success  
> A lovely, easy evening with your favourite people. You feel properly caught up.

**Effects:** Social +5, Stress -5

## Day 277 · Age 50 · The Big Promotion
`work_promotion` · work · Sharing a flat, income 26/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

🪐 *Omen: Mercury is in retrograde (-1 to every roll)*

- **A. Present a brilliant plan (60%, roll +1)  ← chosen**
- B. Out-schmooze Derek (80%, roll +5)
- C. Let Derek have it (60%, roll +1)
- D. Threaten to quit (75%, roll +4)

🎲 **19 +1 = 20** → **High success** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1, 🪐 Mercury is in retrograde -1)

> Your presentation is so good the board gives you a standing ovation and a raise.

**Effects:** Stress +7, Happiness +7 · sets income = 31, personality = {"cheerful": 2, "curious": -2, "active": -1, "driven": 2} · flags shaped_by_work_promotion  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -18; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -2, Intelligence -1, Stress -1  
**Now:** Happiness 98 · Health 100 · Fitness 50 · Intelligence 63 (-1) · Social 71 (-3) · Stress 52 (+8) · Money 984 (+5)
**Life change:** Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

🌱 *Personality: Driven → Very driven*

🏃 **Activities: Study at the library** · 🎲 4 +2 = 6 → Mild failure  
> You fall asleep on a book about the Romans and wake up with Latin printed backwards on your cheek.

**Effects:** Intelligence -2, Stress +1

## Day 278 · Age 50 · Chef Florian Scorch Needs You
`celeb_chef_kitchen` · celebrity_encounters · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- **A. Cook something incredible (65%, roll +2)  ← chosen**
- B. Free the lobster (80%, roll +5)
- C. Out-shout Florian (80%, roll +5)
- D. Find the toilet (65%, roll +2)

🎲 **4 +2 = 6** → **Mild failure** (Best friend +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> Your toast is burnt on one side and frozen on the other. The judges are polite. Florian sighs into a tea towel.

**Effects:** Money -7, Happiness -3, Social -3  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -18; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -1, Intelligence -1, Stress -2  
**Now:** Happiness 94 (-4) · Health 100 · Fitness 50 · Intelligence 60 (-1) · Social 66 (-5) · Stress 53 · Money 982 (-2)

## Day 279 · Age 50 · Professional Mattress Tester
`job_mattress_tester` · weird_jobs · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Sleep with total commitment (80%, roll +5)
- B. Write brutally honest reviews (65%, roll +2)
- **C. Bounce on every bed (80%, roll +5)  ← chosen**
- D. Unionise the display beds (80%, roll +5)

🎲 **17 +5 = 22** → **High success** (Health, Happiness +3, Gym membership +1, Fancy kitchen +1, Spider powers +2, Very cheerful +2, Couch potato -1, In high spirits +1, capped at ±5)

> You discover one mattress has the perfect bounce and invent a new sport on the spot. Children queue to watch. You are a local legend.

**Effects:** Happiness +10, Health +5, Social +5  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -18; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -2, Stress -2  
**Now:** Happiness 98 (+4) · Health 100 · Fitness 50 · Intelligence 60 · Social 68 (+2) · Stress 53 · Money 987 (+5)

🏃 **Activities: Train with your membership** · 🎲 7 +1 = 8 → Mild failure  
> You scan your card, change, look at the weights, and somehow end up in the café with a muffin.

**Effects:** Happiness -2 · flags gym_regular

## Day 280 · Age 50 · The Glowing Mushroom
`food_mystery_mushroom` · food_disasters · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Eat the whole thing (80%, roll +5)
- B. Just give it a little lick (95%, roll +8, easy)
- **C. Sell it to a fancy restaurant (80%, roll +5)  ← chosen**
- D. Put it back and walk away (65%, roll +2)
- E. 🎲 Let fate decide

🎲 **15 +5 = 20** → **High success** (Social +1, Best friend +1, Online cult following +1, Second-hand car +1, In high spirits +1)

> The restaurant pays well and names a dish after you. It's a soup. It glows.

**Effects:** Money +22, Social +5  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -18; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -2, Stress -2  
**Now:** Happiness 94 (-2) · Health 100 · Fitness 50 · Intelligence 60 · Social 70 (+2) · Stress 53 · Money 1014 (+27)

🎂 *Birthday! Now 51.*

## Day 281 · Age 51 · The Great Spoon Debate
`net_spoon_war` · internet_fame · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Write a 40-page rebuttal (65%, roll +2)
- B. Challenge them to a soup-off (65%, roll +2, hard)
- C. Switch to chopsticks (80%, roll +5)
- **D. Log off and go outside (65%, roll +2)  ← chosen**

🎲 **3 +2 = 5** → **High failure** (Best friend +1, In high spirits +1)

> Someone recognises you in the park and shouts 'PEASANT GRIP!' A small crowd forms. A child hands you a spoon to demonstrate.

**Effects:** Stress +7, Health -3  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -18; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Friends cheer you up Happiness +2, Stress -2; Everyday life Happiness -4, Social -1, Stress -3  
**Now:** Happiness 95 (+1) · Health 99 (-1) · Fitness 50 · Intelligence 60 · Social 68 (-2) · Stress 57 (+4) · Money 1019 (+5)

## Day 282 · Age 51 · The Wrong Flight
`travel_wrong_flight` · travel_mishaps · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Pretend you meant to come (80%, roll +5)
- **B. Learn Flumpanian on the spot (65%, roll +2)  ← chosen**
- C. Demand a flight home (70%, roll +3, costs 38)
- D. Run for Grand Duke (80%, roll +5)

🎲 **20 +2 = 22** → **Extreme success** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> You learn all three words and invent a fourth. The Grand Duke makes it official. Schools teach your word now. It means 'pudding'.

**Effects:** Intelligence +15, Social +7  
**Daily life:** Wages Money +31; Clever at work Money +8; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -19; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -3, Intelligence -2, Stress -2  
**Now:** Happiness 94 (-1) · Health 99 · Fitness 50 · Intelligence 73 (+13) · Social 71 (+3) · Stress 57 · Money 1031 (+12)

## Day 283 · Age 51 · The Perpetual Motion Machine
`invent_perpetual_motion` · inventions · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Switch it on properly (55%, roll +0, hard)
- B. Patent it first (70%, roll +3, costs 15)
- **C. Show it to Casey (80%, roll +5)  ← chosen**
- D. Smash it with a hammer (65%, roll +2)
- E. 🎲 Let fate decide

🎲 **18 +5 = 23** → **High success** (Social +1, Best friend +1, Online cult following +1, Second-hand car +1, In high spirits +1)

> Casey is amazed and tells everyone. You're invited to three dinners to explain it, badly.

**Effects:** Social +7  
**Daily life:** Wages Money +31; Clever at work Money +7; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -19; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -3, Intelligence -1, Stress -2  
**Now:** Happiness 93 (-1) · Health 99 · Fitness 50 · Intelligence 72 (-1) · Social 74 (+3) · Stress 57 · Money 1042 (+11)

## Day 284 · Age 51 · Mutiny on the Golden Years
`travel_pensioner_cruise` · travel_mishaps · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Join the mutiny (80%, roll +5)
- B. Lead a counter-mutiny (65%, roll +2, hard)
- C. Negotiate peace (65%, roll +2)
- **D. Hide in the sauna (80%, roll +5)  ← chosen**

🎲 **15 +5 = 20** → **High success** (Health +3, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1, capped at ±5)

> You and the captain bond over sweaty small talk. By the time the ship docks you are best friends and extremely well moisturised.

**Effects:** Stress -10, Health +5  
**Daily life:** Wages Money +31; Clever at work Money +7; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -19; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4, Social -2, Intelligence -1, Stress -1  
**Now:** Happiness 92 (-1) · Health 99 · Fitness 50 · Intelligence 71 (-1) · Social 71 (-3) · Stress 48 (-9) · Money 1053 (+11)

## Day 285 · Age 51 · The Very Nice Neighbour
`neighbour_too_friendly` · neighbours · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

🪞 *Omen: A mirror broke this morning (-2 to every roll)*

- A. Confront him directly (70%, roll +3)
- B. Out-nice him (80%, roll +5)
- **C. Investigate at night (75%, roll +4)  ← chosen**
- D. Just enjoy the casseroles (55%, roll +0)
- E. 🎲 Let fate decide

🎲 **5 +4 = 9** → **Mild failure** (Health, Stress +2, Best friend +1, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1, 🪞 A mirror broke this morning -2)

> You stake out all night and see nothing but a fox. In the morning Barnaby waves and asks if you'd like a blanket for tonight.

**Effects:** Intelligence -3, Stress +3  
**Daily life:** Wages Money +31; Clever at work Money +6; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -19; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -2, Intelligence -1, Stress -1  
**Now:** Happiness 91 (-1) · Health 99 · Fitness 50 · Intelligence 67 (-4) · Social 68 (-3) · Stress 52 (+4) · Money 1063 (+10)

🏃 **Activities: A big night out** · 🎲 5 +5 = 10 → Mild success  
> A fun night, though your feet hurt from the new shoes and you lost your jacket. Worth it, mostly.

**Effects:** Money -15, Social +3, Happiness +2, Stress -2

## Day 286 · Age 51 · The Great Reunion Cook-Off
`family_reunion_cookoff` · family_chaos · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Cook your signature dish (70%, roll +3)
- **B. Sabotage the competition (80%, roll +5)  ← chosen**
- C. Volunteer as judge (80%, roll +5)
- D. Order a takeaway (75%, roll +4, costs 15)

🎲 **5 +5 = 10** → **Mild success** (Intelligence, Social +1, Best friend +1, Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> You win, but you accidentally salted your own dish too. You lift the trophy with a very dry mouth and drink an entire jug of squash.

**Effects:** Happiness +3, Money +4, Stress -2  
**Daily life:** Wages Money +31; Clever at work Money +5; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -19; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -2, Intelligence -1, Stress -1  
**Now:** Happiness 94 (+1) · Health 99 · Fitness 50 · Intelligence 66 (-1) · Social 68 (-3) · Stress 49 (-1) · Money 1061 (+13)

🏃 **Activities: Train with your membership** · 🎲 11 +1 = 12 → Mild success  
> A decent workout, cut short when someone takes your favourite bench and refuses to make eye contact.

**Effects:** Fitness +3, Stress -2 · flags gym_regular

## Day 287 · Age 51 · The Suspicious Inheritance
`family_suspicious_inheritance` · family_chaos · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Accept everything (80%, roll +5)
- B. Ask for a death certificate (65%, roll +2)
- C. Play the cursed accordion (65%, roll +2, hard)
- **D. Just make him a cup of tea (80%, roll +5)  ← chosen**
- E. 🎲 Let fate decide

🎲 **10 +5 = 15** → **High success** (Social +1, Best friend +1, Online cult following +1, Second-hand car +1, In high spirits +1)

> It's the best tea he's had in 80 years (alive or otherwise). He weeps, adds a sum of money to the will and leaves contentedly through the wall.

**Effects:** Money +8, Stress -7  
**Daily life:** Wages Money +31; Clever at work Money +5; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -20; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -1, Intelligence -1  
**Now:** Happiness 93 (-1) · Health 99 · Fitness 53 · Intelligence 65 (-1) · Social 66 (-2) · Stress 42 (-5) · Money 1077 (+16)

🎂 *Birthday! Now 52.*

## Day 288 · Age 52 · The Hedge War
`neighbour_hedge_war` · neighbours · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- **A. Retaliate with topiary (80%, roll +5)  ← chosen**
- B. Invite Clive round for tea (80%, roll +5)
- C. Escalate to the residents' committee (80%, roll +5)
- D. Lean into it (80%, roll +5)

🎲 **5 +5 = 10** → **Mild success** (Intelligence, Health +2, Course certificate +1, Gaming PC +1, Gym membership +1, Spider powers +2, Very easily bored -2, Couch potato -1, In high spirits +1)

> Your hedge Clive looks great from the garden, but from the road it looks like a giant broccoli. Half the street gets the joke, which is enough.

**Effects:** Stress +3, Happiness +5, Social +3  
**Daily life:** Wages Money +31; Clever at work Money +5; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -20; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -5, Social -1, Intelligence -1, Fitness -1  
**Now:** Happiness 96 (+3) · Health 98 (-1) · Fitness 52 (-1) · Intelligence 64 (-1) · Social 67 (+1) · Stress 47 (+5) · Money 1085 (+8)

🏃 **Activities: A big night out** · 🎲 2 +5 = 7 → Mild failure  
> The queue is long, the club is cold and the DJ only plays songs about tractors. You don't remember much after that, and you wake up worried.

**Effects:** Money -15, Happiness -2 · follow-up `night_out_morning_after` on day 290

## Day 289 · Age 52 · The Boss From Hell
`toxic_boss` · work · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Stand up for yourself (80%, roll +5)
- **B. Keep your head down (80%, roll +5, easy)  ← chosen**
- C. Report it to HR (65%, roll +2)
- D. Quit on the spot (65%, roll +2, hard, costs 15)
- E. 🎲 Let fate decide

🎲 **12 +5 = 17** → **High success** (Best friend +1, In high spirits +1, Easy option +3)

> You get a bonus for being reliable. The boss leaves you alone.

**Effects:** Money +6, Stress -2  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -20; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4, Social -1, Intelligence -1  
**Now:** Happiness 93 (-1) · Health 97 (-1) · Fitness 52 · Intelligence 63 (-1) · Social 65 (-2) · Stress 47 · Money 1079 (+9)

🌱 *Personality: Balanced → Thrifty*

## Day 290 · Age 52 · The Morning After
`night_out_morning_after` · friends · follow-up · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Piece the night together (65%, roll +2)
- B. Apologise to everyone (80%, roll +5)
- **C. Stay in bed all day (80%, roll +5)  ← chosen**

🎲 **12 +5 = 17** → **High success** (Health +3, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1, capped at ±5)

> A long, lovely lie-in. By evening you feel human again and the cone looks almost decorative.

**Effects:** Stress -7, Health +3  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -10; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4, Social -1, Intelligence -1  
**Now:** Happiness 92 (-1) · Health 99 (+2) · Fitness 52 · Intelligence 62 (-1) · Social 63 (-2) · Stress 42 (-5) · Money 1092 (+13)

## Day 291 · Age 52 · The Body Double
`celeb_body_double` · celebrity_encounters · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

🐈‍⬛ *Omen: A black cat crossed the path (-1 to every roll)*

- A. Do the helicopter stunt (65%, roll +2, hard, ☠️ deadly)
- B. Do his chat show interview (75%, roll +4)
- **C. Attend his family birthday (80%, roll +5)  ← chosen**
- D. Turn it down (65%, roll +2)

🎲 **20 +5 = 25** → **Extreme success** (Social, Happiness +2, Best friend +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Very cheerful +2, In high spirits +1, 🐈‍⬛ A black cat crossed the path -1, capped at ±5)

> Gran declares you the favourite grandchild. You leave with the biggest slice of cake and a hand-knitted jumper with 'Rex' on it.

**Effects:** Happiness +15, Social +10, Stress -4  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -10; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -5, Social -2, Intelligence -1, Fitness -1  
**Now:** Happiness 98 (+6) · Health 98 (-1) · Fitness 51 (-1) · Intelligence 61 (-1) · Social 70 (+7) · Stress 40 (-2) · Money 1105 (+13)

## Day 292 · Age 52 · The Stranger's Suitcase
`travel_stranger_suitcase` · travel_mishaps · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Wear the waistcoats (80%, roll +5)
- B. Follow 'THE PLAN' (65%, roll +2)
- **C. Investigate the purring (80%, roll +5)  ← chosen**
- D. Return it to lost property (85%, roll +6, easy)

🎲 **19 +5 = 24** → **High success** (Health, Stress +2, Best friend +1, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1, capped at ±5)

> It's a very small, very polite badger. It moves in with you, pays rent in acorns and keeps the flat spotless.

**Effects:** Happiness +10, Stress -7  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -10; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -5, Social -1, Intelligence -1  
**Now:** Happiness 98 · Health 97 (-1) · Fitness 51 · Intelligence 60 (-1) · Social 68 (-2) · Stress 35 (-5) · Money 1118 (+13)

🌱 *🔥 On a roll! 4 high successes in a row: +1 to every roll until the streak breaks.*

🏃 **Activities: Train with your membership** · 🎲 19 +2 = 21 → High success  
> You get your money's worth for once: a full session, a long shower and a smug walk home.

**Effects:** Fitness +7, Stress -5 · flags gym_regular

## Day 293 · Age 52 · Officially Deceased
`admin_legally_dead` · bureaucracy · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- **A. Fill out Form D-47 (Undeath) (75%, roll +4, costs 8)  ← chosen**
- B. Attend your own funeral (80%, roll +5)
- C. Haunt the clerk (80%, roll +5)
- D. Enjoy being dead (75%, roll +4)

🎲 **5 +4 = 9** → **Mild failure** (Intelligence, Stress +1, Best friend +1, Course certificate +1, Gaming PC +1, Very easily bored -2, On a roll (4 in a row) +1, In high spirits +1)

> Only page 62 of the form is accepted. You are now officially 'mostly alive', which the bank won't accept either.

**Effects:** Money -8, Intelligence -2, Stress +3  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -10; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -1  
**Now:** Happiness 96 (-2) · Health 97 · Fitness 58 · Intelligence 58 (-2) · Social 66 (-2) · Stress 35 (+5) · Money 1123 (+5)

🌱 *The winning streak is over.*

🏃 **Activities: Study at the library** · 🎲 8 +2 = 10 → Mild success  
> You learn quite a lot, mostly about the man at the next table who reads with his lips moving.

**Effects:** Intelligence +2, Stress -1

## Day 294 · Age 52 · Grandma Goes Pro
`family_extreme_grandparent` · family_chaos · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Join her team (55%, roll +0, hard)
- B. Be her hype person (80%, roll +5)
- C. Stage an intervention (80%, roll +5)
- **D. Ask for a cut of her money (80%, roll +5)  ← chosen**
- E. 🎲 Let fate decide

🎲 **15 +5 = 20** → **High success** (Social, Money +2, Best friend +1, Online cult following +1, Second-hand car +1, Thrifty +1, In high spirits +1, capped at ±5)

> Nana is so moved by your audacity that she gives you a generous cut and a signed headset.

**Effects:** Money +15, Happiness +5  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -10; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -1, Fitness -1  
**Now:** Happiness 98 (+2) · Health 97 · Fitness 57 (-1) · Intelligence 60 · Social 64 (-2) · Stress 36 (+2) · Money 1151 (+28)

🎂 *Birthday! Now 53.*

## Day 295 · Age 53 · The Sneeze Heard Round the World
`net_viral_sneeze` · internet_fame · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

🧂 *Omen: Somebody spilled the salt (-1 to every roll)*

- A. Become the Sneeze Person (65%, roll +2, hard)
- B. Sign with the cereal company (60%, roll +1)
- C. Delete everything and hide (65%, roll +2)
- **D. Claim the fan did it (75%, roll +4)  ← chosen**

🎲 **3 +4 = 7** → **Mild failure** (Intelligence, Social +1, Best friend +1, Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2, In high spirits +1, 🧂 Somebody spilled the salt -1)

> People half believe you. The fan gets a few followers, you get a lot of comments saying 'suspicious', and nobody gets paid.

**Effects:** Money -7, Happiness -3, Social -2  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -10; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4  
**Now:** Happiness 94 (-4) · Health 96 (-1) · Fitness 57 · Intelligence 60 · Social 61 (-3) · Stress 38 (+2) · Money 1157 (+6)

## Day 296 · Age 53 · Something Went Ping
`fitness_gym_injury` · fitness · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- **A. Rest it properly (80%, roll +5)  ← chosen**
- B. Train through the pain (80%, roll +5)
- C. See a physio (80%, roll +5, costs 22)

🎲 **16 +5 = 21** → **High success** (Health +3, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1, capped at ±5)

> A few quiet days on the sofa and the ping fades. Your back forgives you, mostly.

**Effects:** Health -5, Fitness -5, Stress -5 · flags -gym_regular  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -10; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -4  
**Now:** Happiness 93 (-1) · Health 93 (-3) · Fitness 52 (-5) · Intelligence 60 · Social 60 (-1) · Stress 35 (-3) · Money 1170 (+13)

## Day 297 · Age 53 · Snowed In (Literally)
`season_festive_snow_globe` · seasonal · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Shake your way out (80%, roll +5)
- **B. Befriend the tiny snowman (80%, roll +5)  ← chosen**
- C. Wave for help (80%, roll +5)
- D. Enjoy the snow globe life (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **3 +5 = 8** → **Mild failure** (Social +1, Best friend +1, Online cult following +1, Second-hand car +1, In high spirits +1)

> The snowman is friendly but only speaks in jingles. You learn nothing useful and hum 'Jingle Bells' for a week once you finally escape.

**Effects:** Stress +3  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -11; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -4, Fitness -1  
**Now:** Happiness 92 (-1) · Health 95 (+2) · Fitness 51 (-1) · Intelligence 60 · Social 59 (-1) · Stress 40 (+5) · Money 1182 (+12)

## Day 298 · Age 53 · The Suspicious Inheritance
`family_suspicious_inheritance` · family_chaos · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- **A. Accept everything (80%, roll +5)  ← chosen**
- B. Ask for a death certificate (65%, roll +2)
- C. Play the cursed accordion (65%, roll +2, hard)
- D. Just make him a cup of tea (80%, roll +5)

🎲 **7 +5 = 12** → **Mild success** (Happiness, Stress +2, Best friend +1, Fancy kitchen +1, Very cheerful +2, In high spirits +1, capped at ±5)

> The lighthouse is lovely, but the lamp only works if you sing to it. You do, every night. The passing ships seem to appreciate it.

**Effects:** Money +7, Happiness +3  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -11; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +1; Everyday life Happiness -4  
**Now:** Happiness 94 (+2) · Health 96 (+1) · Fitness 51 · Intelligence 60 · Social 58 (-1) · Stress 42 (+2) · Money 1201 (+19)

🏃 **Activities: Sign up for an evening course** · 🎲 12 +2 = 14 → Mild success  
> The course is great, but you sit next to someone who answers every question before it's asked. The exam is in a few days.

**Effects:** Money -22, Stress +5, Intelligence +3 · follow-up `course_exam` on day 303

## Day 299 · Age 53 · The Rescue Centre
`pet_rescue_centre` · pets_and_animals · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari)

- A. Adopt the wobbly dog (80%, roll +5, costs 15)
- B. Win over the hostile cat (65%, roll +2, hard, costs 15)
- **C. Adopt the tortoise (80%, roll +5, easy, costs 8)  ← chosen**
- D. Just volunteer (80%, roll +5)

🎲 **5 +5 = 10** → **Mild success** (Best friend +1, In high spirits +1, Easy option +3)

> The Professor settles in, but demands a strawberry at exactly the same time every day. You set an alarm. It's weirdly soothing.

**Effects:** Money -8, Stress -2 · sets pets = 1  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -11; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Pets Money -1, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Intelligence -1  
**Now:** Happiness 93 (-1) · Health 96 · Fitness 51 · Intelligence 62 (-1) · Social 57 (-1) · Stress 46 (-1) · Money 1182 (+3)
**Life change:** Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 1 pet (Toast)

## Day 300 · Age 53 · Mistaken for a Pro
`sport_mistaken_athlete` · sports_and_competitions · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 1 pet (Toast)

- A. Play like your life depends on it (65%, roll +2, hard)
- B. Become the goalkeeper (80%, roll +5)
- **C. Fake an injury immediately (75%, roll +4)  ← chosen**
- D. Sign the contract quickly (75%, roll +4)
- E. 🎲 Let fate decide

🎲 **20 +4 = 24** → **Extreme success** (Best friend +1, Online cult following +1, Second-hand car +1, In high spirits +1)

> Your collapse is so moving the stadium falls silent. A film studio signs you for a war epic and you never touch a ball again.

**Effects:** Stress -10, Social +7  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -11; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Pets Money -1, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Intelligence -1, Fitness -1  
**Now:** Happiness 92 (-1) · Health 96 · Fitness 50 (-1) · Intelligence 61 (-1) · Social 63 (+6) · Stress 37 (-9) · Money 1193 (+11)

🏃 **Activities: Train with your membership** · 🎲 14 +1 = 15 → High success  
> You get your money's worth for once: a full session, a long shower and a smug walk home.

**Effects:** Fitness +7, Stress -5 · flags gym_regular

## Day 301 · Age 53 · The Wrong Flight
`travel_wrong_flight` · travel_mishaps · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 1 pet (Toast)

- A. Pretend you meant to come (80%, roll +5)
- B. Learn Flumpanian on the spot (65%, roll +2)
- **C. Demand a flight home (80%, roll +5, costs 38)  ← chosen**
- D. Run for Grand Duke (80%, roll +5)

🎲 **3 +5 = 8** → **Mild failure** (Stress, Money +2, Best friend +1, Thrifty +1, In high spirits +1)

> The next flight home is in three days. You spend them in the airport hotel, which only serves soup.

**Effects:** Money -38, Stress +5, Happiness -1  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -10; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Pets Money -1, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Intelligence -1  
**Now:** Happiness 90 (-2) · Health 96 · Fitness 57 · Intelligence 60 (-1) · Social 62 (-1) · Stress 38 (+6) · Money 1167 (-26)

🎂 *Birthday! Now 54.*

## Day 302 · Age 54 · The Boss From Hell
`toxic_boss` · work · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 1 pet (Toast)

- A. Stand up for yourself (80%, roll +5)
- B. Keep your head down (85%, roll +6, easy)
- **C. Report it to HR (65%, roll +2)  ← chosen**
- D. Quit on the spot (65%, roll +2, hard, costs 15)

🎲 **8 +2 = 10** → **Mild success** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> HR takes your side, but your boss is only moved two desks along. You can still hear the sighing.

**Effects:** Stress -3, Happiness +2  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -10; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Pets Money -1, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4  
**Now:** Happiness 91 (+1) · Health 95 (-1) · Fitness 57 · Intelligence 60 · Social 61 (-1) · Stress 36 (-2) · Money 1179 (+12)

🏃 **Activities: Train with your membership** · 🎲 16 +1 = 17 → High success  
> You get your money's worth for once: a full session, a long shower and a smug walk home.

**Effects:** Fitness +7, Stress -5 · flags gym_regular

## Day 303 · Age 54 · Exam Night
`course_exam` · college · follow-up · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 1 pet (Toast)

- **A. Revise all afternoon (65%, roll +2)  ← chosen**
- B. Wing it (80%, roll +5)

🎲 **10 +2 = 12** → **Mild success** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> You pass, just. The certificate's sticker is slightly crooked, but it's gold and it's yours.

**Effects:** Stress +5, Intelligence +3 · flags course_certificate  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -11; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Pets Money -1, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4, Intelligence -1, Fitness -1  
**Now:** Happiness 90 (-1) · Health 94 (-1) · Fitness 63 (-1) · Intelligence 62 (+2) · Social 60 (-1) · Stress 37 (+6) · Money 1190 (+11)

🏃 **Activities: Go for a run** · 🎲 20 +5 = 25 → Extreme success  
> You run further than ever, a passing jogger nods at you with respect and a dog runs alongside for a mile. Pure joy.

**Effects:** Fitness +7, Happiness +7

## Day 304 · Age 54 · The Charity Fun Run
`fitness_fun_run` · fitness · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 1 pet (Toast)

- A. Run the full 10K (65%, roll +2)
- **B. Walk it in fancy dress (80%, roll +5)  ← chosen**
- C. Cheer from the side (80%, roll +5)

🎲 **19 +5 = 24** → **High success** (Social +1, Best friend +1, Online cult following +1, Second-hand car +1, In high spirits +1)

> You stroll round in a banana costume, waving at children and collecting coins. A lovely morning.

**Effects:** Social +7, Happiness +5  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -11; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Pets Money -1, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -1, Intelligence -1  
**Now:** Happiness 98 (+1) · Health 94 · Fitness 70 · Intelligence 61 (-1) · Social 65 (+5) · Stress 38 (+1) · Money 1201 (+11)

🏃 **Activities: Study at the library** · 🎲 11 +2 = 13 → Mild success  
> You learn quite a lot, mostly about the man at the next table who reads with his lips moving.

**Effects:** Intelligence +2, Stress -1

## Day 305 · Age 54 · The Great Reunion Cook-Off
`family_reunion_cookoff` · family_chaos · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 1 pet (Toast)

- **A. Cook your signature dish (70%, roll +3)  ← chosen**
- B. Sabotage the competition (80%, roll +5)
- C. Volunteer as judge (80%, roll +5)
- D. Order a takeaway (80%, roll +5, costs 15)

🎲 **13 +3 = 16** → **High success** (Intelligence, Stress +1, Best friend +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> Your dish is so good that Aunt Gwendolyn and Uncle Derek stop arguing and cry into the same tea towel. You lift the gravy boat trophy high.

**Effects:** Happiness +10, Social +7  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -11; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Pets Money -1, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -2, Intelligence -1  
**Now:** Happiness 98 · Health 94 · Fitness 70 · Intelligence 62 (-1) · Social 69 (+4) · Stress 38 (+1) · Money 1212 (+11)

## Day 306 · Age 54 · Something Went Ping
`fitness_gym_injury` · fitness · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 1 pet (Toast)

- A. Rest it properly (80%, roll +5)
- **B. Train through the pain (80%, roll +5)  ← chosen**
- C. See a physio (80%, roll +5, costs 22)

🎲 **5 +5 = 10** → **Mild success** (Fitness, Health +2, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1)

> You train gently and it slowly settles, though you groan every time you sit down.

**Effects:** Health -5, Fitness +2, Happiness +2 · flags -gym_regular  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -11; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Pets Money -1, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +3; Everyday life Happiness -5, Social -1, Intelligence -1, Fitness -1  
**Now:** Happiness 98 · Health 92 (-2) · Fitness 71 (+1) · Intelligence 61 (-1) · Social 67 (-2) · Stress 39 (+1) · Money 1223 (+11)

🏃 **Activities: Quiet drinks with friends** · 🎲 8 +5 = 13 → Mild success  
> A nice evening, though one friend spent an hour talking about their new air fryer. You know a lot about air fryers now.

**Effects:** Social +2, Stress -2

## Day 307 · Age 54 · Everything, All at Once
`crisis_everything_at_once` · crisis · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 1 pet (Toast)

- **A. Do all three at once (55%, roll +0, hard)  ← chosen**
- B. Skip the wedding (70%, roll +3)
- C. Send a lookalike to the audit (80%, roll +5)
- D. Hide in a removal box (70%, roll +3)

🎲 **2 +0 = 2** → **High failure** (Intelligence, Stress +1, Best friend +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1, Hard option -3)

> The removal crew delivers your sofa to the church, the auditor finds a receipt for 40 kilos of glitter and Casey isn't speaking to you.

**Effects:** Stress +10, Happiness -7  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -11; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Pets Money -1, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -4, Social -1, Intelligence -1, Stress -1  
**Now:** Happiness 90 (-8) · Health 94 (+2) · Fitness 71 · Intelligence 60 (-1) · Social 67 (-2) · Stress 47 (+10) · Money 1234 (+11)

## Day 308 · Age 54 · The Great Spoon Debate
`net_spoon_war` · internet_fame · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 1 pet (Toast)

- A. Write a 40-page rebuttal (65%, roll +2)
- **B. Challenge them to a soup-off (65%, roll +2, hard)  ← chosen**
- C. Switch to chopsticks (80%, roll +5)
- D. Log off and go outside (65%, roll +2)
- E. 🎲 Let fate decide

🎲 **19 +2 = 21** → **High success** (Health, Stress +2, Best friend +1, Gym membership +1, Spider powers +2, Couch potato -1, In great shape +1, In high spirits +1, Hard option -3, capped at ±5)

> You meet in a car park with 300 spectators. You eat the soup flawlessly. SoupLord turns out to be a lovely retired teacher and you become best friends.

**Effects:** Social +15, Happiness +10, Stress -4  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -11; Work Stress +1; Married life Happiness +1; Raising the kids Money -4, Stress +2, Happiness +1; Pets Money -1, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -3  
**Now:** Happiness 98 (+8) · Health 94 · Fitness 71 · Intelligence 60 · Social 78 (+11) · Stress 44 (-3) · Money 1245 (+11)

🎂 *Birthday! Now 55.*

## Day 309 · Age 55 · The Wardrobe With Opinions
`ghost_possessed_wardrobe` · supernatural · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 1 pet (Toast)

- A. Let the ghost pick your outfit (80%, roll +5)
- B. Go out in your pyjamas (80%, roll +5)
- C. Argue with the wardrobe (65%, roll +2)
- **D. Buy a new, unhaunted wardrobe (75%, roll +4, costs 38)  ← chosen**
- E. 🎲 Let fate decide

🎲 **6 +4 = 10** → **Mild success** (Money, Intelligence +2, Course certificate +1, Gaming PC +1, Very easily bored -2, Thrifty +1, In high spirits +1)

> The new wardrobe works, but the door only opens at one precise angle. At least it doesn't comment on your trousers.

**Effects:** Money -38, Stress -5, Happiness +2  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -11; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Pets Money -1, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -5, Social -3, Fitness -1  
**Now:** Happiness 98 · Health 93 (-1) · Fitness 70 (-1) · Intelligence 60 · Social 74 (-4) · Stress 38 (-6) · Money 1222 (-23)

## Day 310 · Age 55 · Famous Overnight
`net_overnight_celebrity` · internet_fame · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 1 pet (Toast)

- A. Go live and lean into it (80%, roll +5)
- B. Delete every app (70%, roll +3)
- **C. Sell merch immediately (65%, roll +2)  ← chosen**
- D. Post a humble explanation (80%, roll +5)

🎲 **15 +2 = 17** → **High success** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> The mugs fly off the virtual shelves. You make real money from a face you mostly didn't choose.

**Effects:** Money +38, Social +5  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -11; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Pets Money -1, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -3  
**Now:** Happiness 96 (-2) · Health 93 · Fitness 70 · Intelligence 60 · Social 75 (+1) · Stress 37 (-1) · Money 1275 (+53)

## Day 311 · Age 55 · The Mascot of Defeat
`job_failing_mascot` · weird_jobs · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 1 pet (Toast)

- A. Do an inspirational dance (80%, roll +5)
- B. Start a fight with their mascot (80%, roll +5)
- C. Secretly coach the team (65%, roll +2)
- **D. Hide inside the costume (70%, roll +3)  ← chosen**

🎲 **12 +3 = 15** → **High success** (Stress +1, Best friend +1, In high spirits +1)

> You sit perfectly still for 90 minutes. Fans assume you are a statue and leave flowers. You get paid and feel strangely at peace.

**Effects:** Stress -7, Money +8  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -12; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Pets Money -1, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -3  
**Now:** Happiness 94 (-2) · Health 93 · Fitness 70 · Intelligence 60 · Social 71 (-4) · Stress 29 (-8) · Money 1297 (+22)

## Day 312 · Age 55 · The Body Double
`celeb_body_double` · celebrity_encounters · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 1 pet (Toast)

- A. Do the helicopter stunt (65%, roll +2, hard, ☠️ deadly)
- B. Do his chat show interview (80%, roll +5)
- **C. Attend his family birthday (80%, roll +5)  ← chosen**
- D. Turn it down (70%, roll +3)

🎲 **19 +5 = 24** → **High success** (Social, Happiness +2, Best friend +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Very cheerful +2, In high spirits +1, capped at ±5)

> Gran adores you and says you're 'much nicer than usual'. You leave with three slices of cake and an invitation to Christmas.

**Effects:** Happiness +10, Social +7, Stress -3  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -12; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Pets Money -1, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -3, Fitness -1  
**Now:** Happiness 98 (+4) · Health 93 · Fitness 69 (-1) · Intelligence 60 · Social 74 (+3) · Stress 25 (-4) · Money 1311 (+14)

## Day 313 · Age 55 · The Hedge War
`neighbour_hedge_war` · neighbours · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 1 pet (Toast)

🐦 *Omen: A bird pooed on your head (+1 to every roll)*

- A. Retaliate with topiary (80%, roll +5)
- **B. Invite Clive round for tea (80%, roll +5)  ← chosen**
- C. Escalate to the residents' committee (80%, roll +5)
- D. Lean into it (80%, roll +5)

🎲 **20 +5 = 25** → **Extreme success** (Social +2, Best friend +1, Online cult following +1, Second-hand car +1, In high spirits +1, 🐦 A bird pooed on your head +1, capped at ±5)

> Clive turns out to be wonderful company. By the third pot you've planned a joint hedge exhibition, and Clive cries happy tears into a custard cream.

**Effects:** Social +15, Stress -10  
**Daily life:** Wages Money +31; Driven at work Money +6; Rent and bills Money -5; Treats and lifestyle Money -12; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Pets Money -1, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -4  
**Now:** Happiness 96 (-2) · Health 93 · Fitness 69 · Intelligence 60 · Social 84 (+10) · Stress 14 (-11) · Money 1325 (+14)

🌱 *🔥 On a roll! 4 high successes in a row: +1 to every roll until the streak breaks.*

## Day 314 · Age 55 · The Boss From Hell
`toxic_boss` · work · Sharing a flat, income 31/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 1 pet (Toast)

- A. Stand up for yourself (80%, roll +5)
- B. Keep your head down (95%, roll +8, easy)
- C. Report it to HR (70%, roll +3)
- **D. Quit on the spot (65%, roll +2, hard, costs 15)  ← chosen**

🎲 **4 +2 = 6** → **Mild failure** (Money, Social +3, Best friend +1, Online cult following +1, Second-hand car +1, Thrifty +1, On a roll (4 in a row) +1, In high spirits +1, Hard option -3, capped at ±5)

> You walk out with your head high, but the job hunt is slow. You eat a lot of beans while you look.

**Effects:** Money -15, Stress +11, Happiness -5 · sets income = 0  
**Daily life:** Rent and bills Money -5; Treats and lifestyle Money -12; Married life Happiness +1; The grown-up kids visit Happiness +1; Pets Money -1, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -4  
**Now:** Happiness 90 (-6) · Health 93 · Fitness 69 · Intelligence 60 · Social 79 (-5) · Stress 23 (+9) · Money 1287 (-38)
**Life change:** Sharing a flat, income 0/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 1 pet (Toast)

🌱 *The winning streak is over.*

🏃 **Activities: Train with your membership** · 🎲 6 +2 = 8 → Mild failure  
> You scan your card, change, look at the weights, and somehow end up in the café with a muffin.

**Effects:** Happiness -2 · flags gym_regular

## Day 315 · Age 55 · Mutiny on the Golden Years
`travel_pensioner_cruise` · travel_mishaps · Sharing a flat, income 0/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 1 pet (Toast)

- A. Join the mutiny (80%, roll +5)
- B. Lead a counter-mutiny (65%, roll +2, hard)
- **C. Negotiate peace (70%, roll +3)  ← chosen**
- D. Hide in the sauna (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **8 +3 = 11** → **Mild success** (Intelligence, Stress +1, Best friend +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> Peace is reached, but only after you agree to a daily quiz. You lose every day, and the custard creams go to the winners.

**Effects:** Intelligence +3, Stress -3, Social +2  
**Daily life:** Rent and bills Money -5; Treats and lifestyle Money -11; Married life Happiness +1; The grown-up kids visit Happiness +1; Pets Money -1, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3, Social -3, Intelligence -1, Fitness -1  
**Now:** Happiness 88 · Health 93 · Fitness 68 (-1) · Intelligence 62 (+2) · Social 77 (-2) · Stress 18 (-5) · Money 1265 (-22)

🎂 *Birthday! Now 56.*

## Day 316 · Age 56 · The Rescue Centre
`pet_rescue_centre` · pets_and_animals · Sharing a flat, income 0/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 1 pet (Toast)

- A. Adopt the wobbly dog (80%, roll +5, costs 15)
- **B. Win over the hostile cat (65%, roll +2, hard, costs 15)  ← chosen**
- C. Adopt the tortoise (90%, roll +7, easy, costs 8)
- D. Just volunteer (80%, roll +5)

🎲 **17 +2 = 19** → **High success** (Social, Stress +2, Best friend +2, Online cult following +1, Second-hand car +1, In high spirits +1, Hard option -3, capped at ±5)

> After a week of silent judgement, the cat falls asleep on your chest. You may never move again.

**Effects:** Money -15, Happiness +10, Stress -10 · sets pets = 2  
**Daily life:** Rent and bills Money -5; Treats and lifestyle Money -11; Married life Happiness +1; The grown-up kids visit Happiness +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -5, Social -3, Intelligence -1, Stress +1  
**Now:** Happiness 96 (+8) · Health 92 (-1) · Fitness 68 · Intelligence 61 (-1) · Social 73 (-4) · Stress 7 (-11) · Money 1227 (-38)
**Life change:** Sharing a flat, income 0/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

## Day 317 · Age 56 · Something Went Ping
`fitness_gym_injury` · fitness · Sharing a flat, income 0/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- **A. Rest it properly (80%, roll +5)  ← chosen**
- B. Train through the pain (80%, roll +5)
- C. See a physio (80%, roll +5, costs 22)
- D. 🎲 Let fate decide

🎲 **1 +5 = 6** → **Extreme failure** (Health +3, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1, capped at ±5)

> You fall asleep on the sofa in a terrible position and wake up with a ping in your neck too. You now turn your whole body to look at things.

**Effects:** Health -12, Fitness -5 · flags -gym_regular  
**Daily life:** Rent and bills Money -5; Treats and lifestyle Money -11; Married life Happiness +1; The grown-up kids visit Happiness +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -5, Social -2, Intelligence -1, Stress +2  
**Now:** Happiness 94 (-2) · Health 82 (-10) · Fitness 63 (-5) · Intelligence 60 (-1) · Social 70 (-3) · Stress 7 · Money 1204 (-23)

## Day 318 · Age 56 · The Worst Ghost in Britain
`ghost_bad_haunter` · supernatural · Sharing a flat, income 0/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Give him haunting lessons (80%, roll +5)
- **B. Pretend to be terrified (80%, roll +5)  ← chosen**
- C. Charge tourists to see him (80%, roll +5)
- D. Introduce him to a dating app (80%, roll +5)

🎲 **20 +5 = 25** → **Extreme success** (Social, Happiness +2, Best friend +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Very cheerful +2, In high spirits +1, capped at ±5)

> Your scream wakes the whole street. Gerald is promoted to Chief Spectre and sends you a thank-you card written in frost.

**Effects:** Happiness +10, Stress -10  
**Daily life:** Rent and bills Money -5; Treats and lifestyle Money -10; Married life Happiness +1; The grown-up kids visit Happiness +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -5, Social -1, Stress +3, Fitness -1  
**Now:** Happiness 98 (+4) · Health 84 (+2) · Fitness 62 (-1) · Intelligence 60 · Social 68 (-2) · Stress 1 (-6) · Money 1182 (-22)

## Day 319 · Age 56 · The Sneeze Heard Round the World
`net_viral_sneeze` · internet_fame · Sharing a flat, income 0/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Become the Sneeze Person (65%, roll +2, hard)
- **B. Sign with the cereal company (65%, roll +2)  ← chosen**
- C. Delete everything and hide (80%, roll +5)
- D. Claim the fan did it (80%, roll +5)

🎲 **2 +2 = 4** → **High failure** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> The contract makes you eat only Crunch Comets for a year. You now dream in marshmallow shapes.

**Effects:** Money -16, Stress +3  
**Daily life:** Rent and bills Money -5; Treats and lifestyle Money -10; Married life Happiness +1; The grown-up kids visit Happiness +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -5, Social -1, Stress +2  
**Now:** Happiness 96 (-2) · Health 86 (+2) · Fitness 62 · Intelligence 60 · Social 66 (-2) · Stress 4 (+3) · Money 1144 (-38)

## Day 320 · Age 56 · The Great Reunion Cook-Off
`family_reunion_cookoff` · family_chaos · Sharing a flat, income 0/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Cook your signature dish (75%, roll +4)
- B. Sabotage the competition (80%, roll +5)
- C. Volunteer as judge (80%, roll +5)
- **D. Order a takeaway (80%, roll +5, costs 15)  ← chosen**

🎲 **6 +5 = 11** → **Mild success** (Money, Stress +3, Best friend +1, Thrifty +1, In high spirits +1, capped at ±5)

> You come third, behind two relatives who actually cooked. Aunt Gwendolyn asks for the recipe and you have to invent one on the spot.

**Effects:** Money -15, Stress -3, Happiness +3  
**Daily life:** Rent and bills Money -5; Treats and lifestyle Money -10; Married life Happiness +1; The grown-up kids visit Happiness +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -5, Social -1, Stress +2  
**Now:** Happiness 97 (+1) · Health 88 (+2) · Fitness 62 · Intelligence 60 · Social 64 (-2) · Stress 1 (-3) · Money 1107 (-37)

## Day 321 · Age 56 · Snowed In (Literally)
`season_festive_snow_globe` · seasonal · Sharing a flat, income 0/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Shake your way out (80%, roll +5)
- B. Befriend the tiny snowman (80%, roll +5)
- C. Wave for help (80%, roll +5)
- **D. Enjoy the snow globe life (80%, roll +5)  ← chosen**

🎲 **16 +5 = 21** → **High success** (Stress, Happiness +3, Best friend +1, Fancy kitchen +1, Very cheerful +2, In high spirits +1, capped at ±5)

> You make snow angels, have a snowball fight with the snowman and pop out the next morning refreshed and glowing.

**Effects:** Stress -10, Happiness +5  
**Daily life:** Rent and bills Money -5; Treats and lifestyle Money -10; Married life Happiness +1; The grown-up kids visit Happiness +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -5, Stress +3, Fitness -1  
**Now:** Happiness 98 (+1) · Health 90 (+2) · Fitness 61 (-1) · Intelligence 60 · Social 63 (-1) · Stress 1 · Money 1085 (-22)

## Day 322 · Age 56 · The Suspicious Inheritance
`family_suspicious_inheritance` · family_chaos · Sharing a flat, income 0/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Accept everything (80%, roll +5)
- B. Ask for a death certificate (65%, roll +2)
- **C. Play the cursed accordion (65%, roll +2, hard)  ← chosen**
- D. Just make him a cup of tea (80%, roll +5)

🎲 **6 +2 = 8** → **Mild failure** (Happiness, Social +2, Best friend +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Very cheerful +2, In high spirits +1, Hard option -3, capped at ±5)

> The curse is 'mild seagulls'. Only three come, but they follow you everywhere and join in with the chorus, badly.

**Effects:** Happiness -7, Social -5, Stress +3  
**Daily life:** Rent and bills Money -5; Treats and lifestyle Money -9; Married life Happiness +1; The grown-up kids visit Happiness +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +1; Everyday life Happiness -4, Stress +2  
**Now:** Happiness 90 (-8) · Health 91 (+1) · Fitness 61 · Intelligence 60 · Social 57 (-6) · Stress 4 (+3) · Money 1064 (-21)

🎂 *Birthday! Now 57.*

🏃 **Activities: Study at the library** · 🎲 18 +2 = 20 → High success  
> A long, quiet afternoon of reading. You leave with a head full of facts and a strong desire to share them.

**Effects:** Intelligence +5, Stress -3

## Day 323 · Age 57 · The Glowing Mushroom
`food_mystery_mushroom` · food_disasters · Sharing a flat, income 0/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

💇 *Omen: A great hair day (+1 to every roll)*

- A. Eat the whole thing (80%, roll +5)
- B. Just give it a little lick (95%, roll +8, easy)
- **C. Sell it to a fancy restaurant (80%, roll +5)  ← chosen**
- D. Put it back and walk away (80%, roll +5)

🎲 **15 +5 = 20** → **High success** (Best friend +1, Online cult following +1, Second-hand car +1, In high spirits +1, 💇 A great hair day +1)

> The restaurant pays well and names a dish after you. It's a soup. It glows.

**Effects:** Money +22, Social +5  
**Daily life:** Rent and bills Money -5; Treats and lifestyle Money -9; Married life Happiness +1; The grown-up kids visit Happiness +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4, Intelligence -1, Stress +2  
**Now:** Happiness 89 (-1) · Health 90 (-1) · Fitness 61 · Intelligence 64 (-1) · Social 61 (+4) · Stress 1 · Money 1065 (+1)

## Day 324 · Age 57 · Mutiny on the Golden Years
`travel_pensioner_cruise` · travel_mishaps · Sharing a flat, income 0/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Join the mutiny (80%, roll +5)
- B. Lead a counter-mutiny (65%, roll +2, hard)
- **C. Negotiate peace (75%, roll +4)  ← chosen**
- D. Hide in the sauna (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **14 +4 = 18** → **High success** (Intelligence, Stress +2, Best friend +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> You broker the Treaty of the Lido Deck: unlimited custard creams in exchange for steering rights. Peace reigns.

**Effects:** Intelligence +7, Stress -7, Social +5  
**Daily life:** Rent and bills Money -5; Treats and lifestyle Money -9; Married life Happiness +1; The grown-up kids visit Happiness +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -1, Intelligence -1, Stress +3, Fitness -1  
**Now:** Happiness 88 (-1) · Health 90 · Fitness 60 (-1) · Intelligence 70 (+6) · Social 64 (+3) · Stress 1 · Money 1044 (-21)

🏃 **Activities: Quiet drinks with friends** · 🎲 20 +5 = 25 → Extreme success  
> The best kind of evening: deep chats, terrible jokes and a pub quiz you win by one point. You walk home grinning.

**Effects:** Social +7, Stress -7

## Day 325 · Age 57 · The Oddly Specific Fortune Teller
`super_specific_fortune` · supernatural · Sharing a flat, income 0/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

🍀 *Omen: A four-leaf clover (+2 to every roll)*

- A. Accept the sandwich (80%, roll +5)
- B. Refuse the sandwich (80%, roll +5)
- C. Ask Zelda for more details (80%, roll +5)
- **D. Become a fortune teller too (80%, roll +5)  ← chosen**

🎲 **17 +5 = 22** → **High success** (Social, Intelligence +1, Best friend +1, Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2, In high spirits +1, 🍀 A four-leaf clover +2, capped at ±5)

> You set up a booth next to Zelda's and announce vague but confident predictions. People love it. Zelda calls you her rival, which is the best compliment you've ever had.

**Effects:** Social +7, Money +8, Happiness +5  
**Daily life:** Rent and bills Money -5; Treats and lifestyle Money -9; Married life Happiness +1; The grown-up kids visit Happiness +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -3, Intelligence -1, Stress +3  
**Now:** Happiness 92 (+4) · Health 90 · Fitness 60 · Intelligence 69 (-1) · Social 74 (+3) · Stress 1 (+1) · Money 1031 (-13)

## Day 326 · Age 57 · The Secret Gift Exchange
`season_festive_secret_gift` · seasonal · Sharing a flat, income 0/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Hunt down the perfect gift (80%, roll +5, costs 15)
- **B. Regift something from the cupboard (80%, roll +5)  ← chosen**
- C. Make something by hand (80%, roll +5)
- D. Swap names with Casey (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **7 +5 = 12** → **Mild success** (Stress +3, Best friend +1, In high spirits +1)

> The regift is fine, but you forgot to remove the gift tag. You quickly cross out your name and write 'Love, Santa'.

**Effects:** Stress -2, Happiness +2  
**Daily life:** Rent and bills Money -5; Treats and lifestyle Money -9; Married life Happiness +1; The grown-up kids visit Happiness +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Social -2, Intelligence -1, Stress +3  
**Now:** Happiness 93 (+1) · Health 90 · Fitness 60 · Intelligence 68 (-1) · Social 71 (-3) · Stress 1 · Money 1010 (-21)

🏃 **Activities: Study at the library** · 🎲 14 +2 = 16 → High success  
> A long, quiet afternoon of reading. You leave with a head full of facts and a strong desire to share them.

**Effects:** Intelligence +5, Stress -3

## Day 327 · Age 57 · Chef Florian Scorch Needs You
`celeb_chef_kitchen` · celebrity_encounters · Sharing a flat, income 0/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

🥠 *Omen: An ominous fortune cookie (-1 to every roll)*

- A. Cook something incredible (70%, roll +3)
- **B. Free the lobster (80%, roll +5)  ← chosen**
- C. Out-shout Florian (80%, roll +5)
- D. Find the toilet (75%, roll +4)

🎲 **12 +5 = 17** → **High success** (Health +3, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1, 🥠 An ominous fortune cookie -1)

> You sprint Lionel to the river live on air. The nation cheers. Lionel becomes the show's new mascot and you its official lobster liaison.

**Effects:** Happiness +10, Social +7  
**Daily life:** Rent and bills Money -5; Treats and lifestyle Money -9; Married life Happiness +1; The grown-up kids visit Happiness +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -3, Intelligence -1, Stress +3, Fitness -1  
**Now:** Happiness 98 (+5) · Health 90 · Fitness 59 (-1) · Intelligence 72 (-1) · Social 74 (+3) · Stress 1 (+1) · Money 989 (-21)

## Day 328 · Age 57 · The Great Spoon Debate
`net_spoon_war` · internet_fame · Sharing a flat, income 0/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Write a 40-page rebuttal (65%, roll +2)
- B. Challenge them to a soup-off (65%, roll +2, hard)
- C. Switch to chopsticks (80%, roll +5)
- **D. Log off and go outside (80%, roll +5)  ← chosen**

🎲 **10 +5 = 15** → **High success** (Stress +3, Best friend +1, In high spirits +1)

> You go for a long walk, feel at peace, and come back to find the thread has moved on to arguing about forks.

**Effects:** Stress -10, Health +5  
**Daily life:** Rent and bills Money -5; Treats and lifestyle Money -8; Married life Happiness +1; The grown-up kids visit Happiness +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -5, Social -2, Intelligence -1, Stress +3  
**Now:** Happiness 96 (-2) · Health 94 (+4) · Fitness 59 · Intelligence 71 (-1) · Social 71 (-3) · Stress 1 · Money 969 (-20)

## Day 329 · Age 57 · The Starter Has Started
`food_sentient_sourdough` · food_disasters · Sharing a flat, income 0/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Bake it immediately (80%, roll +5)
- B. Adopt it as family (80%, roll +5)
- **C. Enter it in a talent show (80%, roll +5)  ← chosen**
- D. Flee the kitchen (80%, roll +5)

🎲 **6 +5 = 11** → **Mild success** (Social +1, Best friend +1, Online cult following +1, Second-hand car +1, In high spirits +1)

> The starter sings beautifully, but only half the song. It wins third place and a voucher, then sulks in its jar for a week.

**Effects:** Money +7, Social +3  
**Daily life:** Rent and bills Money -5; Treats and lifestyle Money -8; Married life Happiness +1; The grown-up kids visit Happiness +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -5, Social -2, Intelligence -1, Stress +2  
**Now:** Happiness 94 (-2) · Health 93 (-1) · Fitness 59 · Intelligence 70 (-1) · Social 71 · Stress 1 · Money 956 (-13)

🎂 *Birthday! Now 58.*

🏃 **Activities: Study at the library** · 🎲 18 +2 = 20 → High success  
> A long, quiet afternoon of reading. You leave with a head full of facts and a strong desire to share them.

**Effects:** Intelligence +5, Stress -3

## Day 330 · Age 58 · The Great Reunion Cook-Off
`family_reunion_cookoff` · family_chaos · Sharing a flat, income 0/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

🌈 *Omen: A double rainbow (+1 to every roll)*

- A. Cook your signature dish (80%, roll +5)
- B. Sabotage the competition (80%, roll +5)
- **C. Volunteer as judge (80%, roll +5)  ← chosen**
- D. Order a takeaway (80%, roll +5, costs 15)

🎲 **11 +5 = 16** → **High success** (Health, Social +2, Best friend +1, Online cult following +1, Second-hand car +1, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1, 🌈 A double rainbow +1, capped at ±5)

> You eat 37 dishes, give everyone a diplomatic 'joint first place' and are hailed as the family's wisest member. Nobody remembers who won.

**Effects:** Social +10, Happiness +7, Health +3  
**Daily life:** Rent and bills Money -5; Treats and lifestyle Money -8; Married life Happiness +1; The grown-up kids visit Happiness +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -5, Social -3, Intelligence -2, Stress +3, Fitness -1  
**Now:** Happiness 98 (+4) · Health 95 (+2) · Fitness 58 (-1) · Intelligence 73 (-2) · Social 77 (+6) · Stress 1 (+1) · Money 936 (-20)

## Day 331 · Age 58 · The Job Centre
`work_job_hunt` · work · Sharing a flat, income 0/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Office job at Grey Box Ltd (70%, roll +3)
- B. Kitchen porter at Burger Baron (80%, roll +5)
- **C. Professional queue stander (80%, roll +5)  ← chosen**
- D. The damp leaflet (65%, roll +2, hard)

🎲 **19 +5 = 24** → **High success** (Stress +3, Best friend +1, In high spirits +1)

> You have a gift for standing. Celebrities book you weeks in advance.

**Effects:** Stress -3, Happiness +3 · sets income = 6  
**Daily life:** Wages Money +6; Clever at work Money +1; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -8; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -5, Social -3, Intelligence -1, Stress +3  
**Now:** Happiness 98 · Health 94 (-1) · Fitness 58 · Intelligence 72 (-1) · Social 73 (-4) · Stress 2 (+1) · Money 924 (-12)
**Life change:** Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

## Day 332 · Age 58 · The Goose Remembers
`pet_goose_vendetta` · pets_and_animals · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

🐦 *Omen: A bird pooed on your head (+1 to every roll)*

- A. Offer a peace loaf (80%, roll +5)
- B. Challenge it to a duel (65%, roll +2, hard, ☠️ deadly)
- **C. Hire a goose lawyer (80%, roll +5, costs 15)  ← chosen**
- D. Move to another town (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **18 +5 = 23** → **High success** (Money, Intelligence +2, Course certificate +1, Gaming PC +1, Very easily bored -2, Thrifty +1, In high spirits +1, 🐦 A bird pooed on your head +1)

> Your lawyer, a very serious swan named Reginald, negotiates a settlement: you get your keys, the goose gets weekend visitation rights to your garden.

**Effects:** Money -15, Stress -7, Intelligence +5  
**Daily life:** Wages Money +6; Clever at work Money +2; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -8; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -5, Social -2, Intelligence -2, Stress +3  
**Now:** Happiness 96 (-2) · Health 93 (-1) · Fitness 58 · Intelligence 75 (+3) · Social 70 (-3) · Stress 2 · Money 898 (-26)

## Day 333 · Age 58 · Your Future Is Now (Your Job)
`job_fortune_cookie_writer` · weird_jobs · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

🧂 *Omen: Somebody spilled the salt (-1 to every roll)*

- A. Write genuinely wise fortunes (65%, roll +2)
- **B. Make the fortunes oddly specific (80%, roll +5)  ← chosen**
- C. Copy-paste 'Help, I'm trapped' (75%, roll +4)
- D. Hide a treasure map in them (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **2 +5 = 7** → **Mild failure** (Happiness +3, Fancy kitchen +1, Very cheerful +2, In high spirits +1, 🧂 Somebody spilled the salt -1, capped at ±5)

> Nothing comes true, except that one diner avoided a blue van that turned out to be an ice cream van. They write in to complain about the missed ice cream.

**Effects:** Happiness -5, Money -4, Social -2  
**Daily life:** Wages Money +6; Clever at work Money +2; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -7; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4, Social -1, Intelligence -2, Stress +2, Fitness -1  
**Now:** Happiness 90 (-6) · Health 92 (-1) · Fitness 57 (-1) · Intelligence 73 (-2) · Social 66 (-4) · Stress 3 (+1) · Money 884 (-14)

## Day 334 · Age 58 · The Sneeze Heard Round the World
`net_viral_sneeze` · internet_fame · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

🪞 *Omen: A mirror broke this morning (-2 to every roll)*

- **A. Become the Sneeze Person (65%, roll +2, hard)  ← chosen**
- B. Sign with the cereal company (60%, roll +1)
- C. Delete everything and hide (70%, roll +3)
- D. Claim the fan did it (70%, roll +3)

🎲 **12 +2 = 14** → **Mild success** (Social, Happiness +2, Best friend +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Very cheerful +2, In high spirits +1, 🪞 A mirror broke this morning -2, Hard option -3, capped at ±5)

> The hoodies sell, but only in one size: extra small. You sneeze on command every weekend to shift the rest of the stock.

**Effects:** Money +11, Social +7, Happiness +3 · sets personality = {"cheerful": 2, "curious": -2, "active": -1, "driven": 2, "spender": -1, "outgoing": 1} · flags shaped_by_net_viral_sneeze  
**Daily life:** Wages Money +6; Clever at work Money +1; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -7; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4, Social -1, Intelligence -1, Stress +2  
**Now:** Happiness 92 (+2) · Health 91 (-1) · Fitness 57 · Intelligence 72 (-1) · Social 71 (+5) · Stress 5 (+2) · Money 884

🌱 *Personality: Balanced → Outgoing*

## Day 335 · Age 58 · Professional Mattress Tester
`job_mattress_tester` · weird_jobs · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Sleep with total commitment (80%, roll +5)
- **B. Write brutally honest reviews (65%, roll +2)  ← chosen**
- C. Bounce on every bed (80%, roll +5)
- D. Unionise the display beds (80%, roll +5)

🎲 **10 +2 = 12** → **Mild success** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> Your review makes it onto the box, but only the first half: 'like being hugged'. The rest is quietly changed to 'by a cloud'.

**Effects:** Intelligence +2, Money +4  
**Daily life:** Wages Money +6; Clever at work Money +1; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -7; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4, Social -1, Intelligence -2, Stress +2  
**Now:** Happiness 91 (-1) · Health 90 (-1) · Fitness 57 · Intelligence 72 · Social 69 (-2) · Stress 7 (+2) · Money 877 (-7)

## Day 336 · Age 58 · The Great Spoon Debate
`net_spoon_war` · internet_fame · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Write a 40-page rebuttal (65%, roll +2)
- **B. Challenge them to a soup-off (65%, roll +2, hard)  ← chosen**
- C. Switch to chopsticks (80%, roll +5)
- D. Log off and go outside (80%, roll +5)

🎲 **1 +2 = 3** → **Extreme failure** (Health, Stress +3, Best friend +1, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1, Hard option -3, capped at ±5)

> You trip on the way to the table and wear the soup like a hat. 300 spectators film it. The clip is on the evening news, twice.

**Effects:** Social -15, Happiness -10, Stress +4  
**Daily life:** Wages Money +6; Clever at work Money +1; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -7; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -2, Intelligence -1, Stress +1, Fitness -1  
**Now:** Happiness 82 (-9) · Health 89 (-1) · Fitness 56 (-1) · Intelligence 71 (-1) · Social 53 (-16) · Stress 12 (+5) · Money 866 (-11)

🎂 *Birthday! Now 59.*

## Day 337 · Age 59 · The Secret Gift Exchange
`season_festive_secret_gift` · seasonal · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Hunt down the perfect gift (80%, roll +5, costs 15)
- **B. Regift something from the cupboard (80%, roll +5)  ← chosen**
- C. Make something by hand (80%, roll +5)
- D. Swap names with Casey (80%, roll +5)

🎲 **8 +5 = 13** → **Mild success** (Stress +3, Best friend +1, In high spirits +1)

> The regift is fine, but you forgot to remove the gift tag. You quickly cross out your name and write 'Love, Santa'.

**Effects:** Stress -2, Happiness +2  
**Daily life:** Wages Money +6; Clever at work Money +1; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -7; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -2, Intelligence -1, Stress +1  
**Now:** Happiness 85 (+3) · Health 88 (-1) · Fitness 56 · Intelligence 70 (-1) · Social 52 (-1) · Stress 11 (-1) · Money 855 (-11)

## Day 338 · Age 59 · The Worst Ghost in Britain
`ghost_bad_haunter` · supernatural · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Give him haunting lessons (80%, roll +5)
- B. Pretend to be terrified (80%, roll +5)
- **C. Charge tourists to see him (80%, roll +5)  ← chosen**
- D. Introduce him to a dating app (80%, roll +5)

🎲 **4 +5 = 9** → **Mild failure** (Social, Money +2, Best friend +1, Online cult following +1, Second-hand car +1, Thrifty +1, Outgoing +1, In high spirits +1, capped at ±5)

> Gerald appears for one tourist, who thinks it's a projector trick. You refund half of them and keep the rest for teaspoons.

**Effects:** Money -7, Social -2  
**Daily life:** Wages Money +6; Clever at work Money +1; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -7; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -3, Intelligence -1, Stress +1  
**Now:** Happiness 85 · Health 87 (-1) · Fitness 56 · Intelligence 69 (-1) · Social 49 (-3) · Stress 12 (+1) · Money 837 (-18)

🏃 **Activities: A big night out** · 🎲 5 +5 = 10 → Mild success  
> A fun night, though your feet hurt from the new shoes and you lost your jacket. Worth it, mostly.

**Effects:** Money -15, Social +3, Happiness +2, Stress -2

## Day 339 · Age 59 · Grandma Goes Pro
`family_extreme_grandparent` · family_chaos · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Join her team (55%, roll +0, hard)
- **B. Be her hype person (80%, roll +5)  ← chosen**
- C. Stage an intervention (80%, roll +5)
- D. Ask for a cut of her money (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **11 +5 = 16** → **High success** (Social, Health +1, Best friend +1, Online cult following +1, Second-hand car +1, Gym membership +1, Spider powers +2, Couch potato -1, Outgoing +1, Bickering -1, In high spirits +1, capped at ±5)

> Your hype is legendary. The crowd chants your name. Nana gets you a sponsorship deal for a brand of very loud whistles.

**Effects:** Social +10, Happiness +7  
**Daily life:** Wages Money +6; Clever at work Money +1; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -7; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Intelligence -1, Stress +1, Fitness -1  
**Now:** Happiness 93 (+6) · Health 87 · Fitness 55 (-1) · Intelligence 68 (-1) · Social 61 (+9) · Stress 11 (+1) · Money 811 (-11)

## Day 340 · Age 59 · Mistaken for a Pro
`sport_mistaken_athlete` · sports_and_competitions · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Play like your life depends on it (65%, roll +2, hard)
- B. Become the goalkeeper (80%, roll +5)
- **C. Fake an injury immediately (80%, roll +5)  ← chosen**
- D. Sign the contract quickly (75%, roll +4)

🎲 **7 +5 = 12** → **Mild success** (Social +1, Best friend +1, Online cult following +1, Second-hand car +1, Outgoing +1, In high spirits +1, capped at ±5)

> You're subbed off, but the stretcher bearers drop you twice on the way. You sit out the match on a nice warm bench.

**Effects:** Stress -3, Social +2  
**Daily life:** Wages Money +6; Clever at work Money +1; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -7; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Intelligence -1, Stress +1  
**Now:** Happiness 92 (-1) · Health 87 · Fitness 55 · Intelligence 67 (-1) · Social 62 (+1) · Stress 9 (-2) · Money 800 (-11)

## Day 341 · Age 59 · The Big Promotion
`work_promotion` · work · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Present a brilliant plan (65%, roll +2)
- **B. Out-schmooze Derek (80%, roll +5)  ← chosen**
- C. Let Derek have it (80%, roll +5)
- D. Threaten to quit (80%, roll +5)

🎲 **4 +5 = 9** → **Mild failure** (Social +1, Best friend +1, Online cult following +1, Second-hand car +1, Outgoing +1, In high spirits +1, capped at ±5)

> Your coffee runs are good, but Derek brings pastries. The board is fond of you, but fonder of pastries.

**Effects:** Stress +5, Social -2, Happiness -2  
**Daily life:** Wages Money +6; Clever at work Money +1; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -7; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Intelligence -1, Stress +1  
**Now:** Happiness 89 (-3) · Health 87 · Fitness 55 · Intelligence 66 (-1) · Social 59 (-3) · Stress 15 (+6) · Money 789 (-11)

## Day 342 · Age 59 · The Mascot of Defeat
`job_failing_mascot` · weird_jobs · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Do an inspirational dance (80%, roll +5)
- B. Start a fight with their mascot (80%, roll +5)
- **C. Secretly coach the team (65%, roll +2)  ← chosen**
- D. Hide inside the costume (75%, roll +4)

🎲 **20 +2 = 22** → **Extreme success** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> Your tactics are so good the Turnips win, the manager resigns in your favour and your whispered team talks become a bestselling coaching book.

**Effects:** Intelligence +10, Social +7, Money +12  
**Daily life:** Wages Money +6; Clever at work Money +2; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -7; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Intelligence -2, Fitness -1  
**Now:** Happiness 88 (-1) · Health 87 · Fitness 54 (-1) · Intelligence 74 (+8) · Social 65 (+6) · Stress 15 · Money 791 (+2)

🏃 **Activities: Go for a run** · 🎲 16 +4 = 20 → High success  
> A lovely run. Your lungs burn, the park is beautiful and you get home feeling brand new.

**Effects:** Fitness +5, Happiness +5

## Day 343 · Age 59 · The Vet Bill
`pet_vet_bill` · pets_and_animals · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- **A. Rush to the emergency vet (95%, roll +8, easy, costs 22)  ← chosen**
- B. Wait and see (80%, roll +5)
- C. Pet insurance claim (70%, roll +3)
- D. Make it famous (65%, roll +2, hard)

🎲 **3 +8 = 11** → **Mild success** (Social +1, Best friend +1, Online cult following +1, Second-hand car +1, Outgoing +1, In high spirits +1, Easy option +3, capped at ±5)

> Toast is fine, but the vet only finds the keys and the sock. The duck is 'expected to make its own way out'. It squeaks occasionally.

**Effects:** Money -22, Stress -2  
**Daily life:** Wages Money +6; Clever at work Money +1; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -6; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Intelligence -2, Stress +1  
**Now:** Happiness 92 (-1) · Health 87 · Fitness 59 · Intelligence 72 (-2) · Social 64 (-1) · Stress 14 (-1) · Money 759 (-32)

🎂 *Birthday! Now 60.*

## Day 344 · Age 60 · The Suspicious Inheritance
`family_suspicious_inheritance` · family_chaos · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Accept everything (80%, roll +5)
- **B. Ask for a death certificate (60%, roll +1)  ← chosen**
- C. Play the cursed accordion (65%, roll +2, hard)
- D. Just make him a cup of tea (80%, roll +5)

🎲 **9 +1 = 10** → **Mild success** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, Bickering -1, In high spirits +1)

> You expose Clive, who insists on finishing the tea in the cape first. You do become friends, though the cape never comes off.

**Effects:** Intelligence +3, Social +3  
**Daily life:** Wages Money +6; Clever at work Money +2; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -6; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4, Intelligence -2, Stress +1  
**Now:** Happiness 91 (-1) · Health 86 (-1) · Fitness 59 · Intelligence 73 (+1) · Social 66 (+2) · Stress 15 (+1) · Money 750 (-9)

🏃 **Activities: Quiet drinks with friends** · 🎲 1 +5 = 6 → Extreme failure  
> You lose the pub quiz to a team called "Quiz Team Aguilera" and take it far too personally. Words are said.

**Effects:** Social -5, Stress +5

## Day 345 · Age 60 · Best in Show
`pet_best_in_show` · pets_and_animals · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Train hard for weeks (65%, roll +2, hard)
- **B. Fancy costume (80%, roll +5, costs 8)  ← chosen**
- C. Spy on Duchess (75%, roll +4)
- D. Just enjoy the day (90%, roll +7, easy)

🎲 **8 +5 = 13** → **Mild success** (Social, Happiness +2, Best friend +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Very cheerful +2, Outgoing +1, In high spirits +1, capped at ±5)

> Toast looks dashing for exactly ten seconds before shrugging off the tuxedo. The photo is still lovely, if a little blurry.

**Effects:** Money -8, Happiness +3, Social +3  
**Daily life:** Wages Money +6; Clever at work Money +1; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -6; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4, Intelligence -1, Fitness -1  
**Now:** Happiness 93 (+2) · Health 85 (-1) · Fitness 58 (-1) · Intelligence 72 (-1) · Social 63 (+2) · Stress 20 · Money 732 (-18)

🏃 **Activities: Ask for a pay rise** · 🎲 2 +5 = 7 → Mild failure  
> Your boss says they'll "look into it". They look into it the way you look into your gym bag: never.

**Effects:** Stress +5, Happiness -2

## Day 346 · Age 60 · Great-Aunt Mildred's Trifle
`food_cursed_trifle` · food_disasters · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Follow it exactly (80%, roll +5)
- **B. Skip the chanting (75%, roll +4)  ← chosen**
- C. Improve the recipe (65%, roll +2)
- D. Buy one and lie (80%, roll +5, costs 8)

🎲 **3 +4 = 7** → **Mild failure** (Stress +2, Best friend +1, In high spirits +1)

> The trifle tastes fine, but the custard hums the chant under its breath all through dinner. Everyone pretends not to hear it.

**Effects:** Happiness -3, Stress +3  
**Daily life:** Wages Money +6; Clever at work Money +1; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -6; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3, Intelligence -1  
**Now:** Happiness 88 (-3) · Health 85 · Fitness 58 · Intelligence 71 (-1) · Social 62 (-1) · Stress 28 (+3) · Money 722 (-10)

## Day 347 · Age 60 · Grandma Goes Pro
`family_extreme_grandparent` · family_chaos · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Join her team (50%, roll -1, hard)
- B. Be her hype person (80%, roll +5)
- C. Stage an intervention (80%, roll +5)
- **D. Ask for a cut of her money (80%, roll +5)  ← chosen**

🎲 **11 +5 = 16** → **High success** (Social, Money +2, Best friend +1, Online cult following +1, Second-hand car +1, Thrifty +1, Outgoing +1, Bickering -1, In high spirits +1, capped at ±5)

> Nana is so moved by your audacity that she gives you a generous cut and a signed headset.

**Effects:** Money +15, Happiness +5  
**Daily life:** Wages Money +6; Clever at work Money +1; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -6; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Intelligence -1  
**Now:** Happiness 92 (+4) · Health 85 · Fitness 58 · Intelligence 70 (-1) · Social 61 (-1) · Stress 28 · Money 727 (+5)

## Day 348 · Age 60 · The Goose Remembers
`pet_goose_vendetta` · pets_and_animals · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Offer a peace loaf (80%, roll +5)
- B. Challenge it to a duel (65%, roll +2, hard, ☠️ deadly)
- C. Hire a goose lawyer (75%, roll +4, costs 15)
- **D. Move to another town (70%, roll +3)  ← chosen**

🎲 **16 +3 = 19** → **High success** (Stress +1, Best friend +1, In high spirits +1)

> You start a quiet life two towns over. The air is peaceful. Not a feather in sight.

**Effects:** Stress -10, Happiness +5  
**Daily life:** Wages Money +6; Clever at work Money +1; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -6; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Intelligence -1, Fitness -1  
**Now:** Happiness 95 (+3) · Health 85 · Fitness 57 (-1) · Intelligence 69 (-1) · Social 60 (-1) · Stress 18 (-10) · Money 717 (-10)

## Day 349 · Age 60 · The Great Spoon Debate
`net_spoon_war` · internet_fame · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Write a 40-page rebuttal (65%, roll +2)
- B. Challenge them to a soup-off (65%, roll +2, hard)
- C. Switch to chopsticks (80%, roll +5)
- **D. Log off and go outside (75%, roll +4)  ← chosen**

🎲 **14 +4 = 18** → **High success** (Stress +2, Best friend +1, In high spirits +1)

> You go for a long walk, feel at peace, and come back to find the thread has moved on to arguing about forks.

**Effects:** Stress -10, Health +5  
**Daily life:** Wages Money +6; Clever at work Money +1; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -6; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4, Intelligence -1, Stress +1  
**Now:** Happiness 94 (-1) · Health 89 (+4) · Fitness 57 · Intelligence 68 (-1) · Social 59 (-1) · Stress 9 (-9) · Money 707 (-10)

## Day 350 · Age 60 · The Suspicious Inheritance
`family_suspicious_inheritance` · family_chaos · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Accept everything (80%, roll +5)
- **B. Ask for a death certificate (60%, roll +1)  ← chosen**
- C. Play the cursed accordion (65%, roll +2, hard)
- D. Just make him a cup of tea (80%, roll +5)

🎲 **8 +1 = 9** → **Mild failure** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, Bickering -1, In high spirits +1)

> The certificate looks real, so you apologise to the dead man. The apology is accepted, but only after you sign a form saying you believe in ghosts.

**Effects:** Intelligence -3, Social -3  
**Daily life:** Wages Money +6; Clever at work Money +1; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -6; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4, Intelligence -1, Stress +1  
**Now:** Happiness 93 (-1) · Health 88 (-1) · Fitness 57 · Intelligence 64 (-4) · Social 55 (-4) · Stress 10 (+1) · Money 697 (-10)

🎂 *Birthday! Now 61.*

## Day 351 · Age 61 · The Wrong Flight
`travel_wrong_flight` · travel_mishaps · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Pretend you meant to come (80%, roll +5)
- B. Learn Flumpanian on the spot (65%, roll +2)
- C. Demand a flight home (80%, roll +5, costs 38)
- **D. Run for Grand Duke (80%, roll +5)  ← chosen**
- E. 🎲 Let fate decide

🎲 **19 +5 = 24** → **High success** (Social, Happiness +2, Best friend +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Very cheerful +2, Outgoing +1, In high spirits +1, capped at ±5)

> You win by a landslide of 4 votes to 1. The 1 was the current Grand Duke, who is a swan. He takes it graciously.

**Effects:** Stress +5, Happiness +10, Social +7, Money +8  
**Daily life:** Wages Money +6; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -6; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -5, Intelligence -1, Fitness -1  
**Now:** Happiness 98 (+5) · Health 87 (-1) · Fitness 56 (-1) · Intelligence 63 (-1) · Social 61 (+6) · Stress 15 (+5) · Money 694 (-3)

## Day 352 · Age 61 · The Secret Gift Exchange
`season_festive_secret_gift` · seasonal · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- **A. Hunt down the perfect gift (80%, roll +5, costs 15)  ← chosen**
- B. Regift something from the cupboard (75%, roll +4)
- C. Make something by hand (80%, roll +5)
- D. Swap names with Casey (80%, roll +5)

🎲 **14 +5 = 19** → **High success** (Intelligence, Social +1, Best friend +1, Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2, Outgoing +1, In high spirits +1, capped at ±5)

> Your thoughtful gift lands perfectly. They beam, everyone else's presents look lazy by comparison and you glow with festive pride.

**Effects:** Money -15, Social +10, Happiness +7  
**Daily life:** Wages Money +6; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -5, Social -1, Intelligence -1  
**Now:** Happiness 98 · Health 86 (-1) · Fitness 56 · Intelligence 62 (-1) · Social 69 (+8) · Stress 15 · Money 669 (-25)

🏃 **Activities: Go for a run** · 🎲 12 +4 = 16 → High success  
> A lovely run. Your lungs burn, the park is beautiful and you get home feeling brand new.

**Effects:** Fitness +5, Happiness +5

## Day 353 · Age 61 · The Parrot Will See You Now
`job_parrot_interview` · weird_jobs · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Answer every question seriously (75%, roll +4)
- B. Squawk back at him (80%, roll +5)
- **C. Bribe him with a cracker (80%, roll +5)  ← chosen**
- D. Ask who's interviewing who (80%, roll +5)

🎲 **19 +5 = 24** → **High success** (Money +3, Thrifty +1, In high spirits +1)

> Mr Pickles accepts the cracker and stamps your application with his foot. You start Monday. You suspect this is how the CEO got hired too.

**Effects:** Money +15, Stress -5  
**Daily life:** Wages Money +6; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -5, Intelligence -1, Stress +1  
**Now:** Happiness 98 (-2) · Health 85 (-1) · Fitness 61 · Intelligence 61 (-1) · Social 68 (-1) · Stress 11 (-4) · Money 674 (+5)

## Day 354 · Age 61 · The Sneeze Heard Round the World
`net_viral_sneeze` · internet_fame · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

🐦 *Omen: A bird pooed on your head (+1 to every roll)*

- **A. Become the Sneeze Person (65%, roll +2, hard)  ← chosen**
- B. Sign with the cereal company (70%, roll +3)
- C. Delete everything and hide (80%, roll +5)
- D. Claim the fan did it (80%, roll +5)

🎲 **12 +2 = 14** → **Mild success** (Social, Happiness +2, Best friend +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Very cheerful +2, Outgoing +1, In high spirits +1, 🐦 A bird pooed on your head +1, Hard option -3, capped at ±5)

> The hoodies sell, but only in one size: extra small. You sneeze on command every weekend to shift the rest of the stock.

**Effects:** Money +11, Social +7, Happiness +3  
**Daily life:** Wages Money +6; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -5, Social -1, Intelligence -1, Stress +1, Fitness -1  
**Now:** Happiness 98 · Health 84 (-1) · Fitness 60 (-1) · Intelligence 60 (-1) · Social 73 (+5) · Stress 12 (+1) · Money 675 (+1)

## Day 355 · Age 61 · Grandma Goes Pro
`family_extreme_grandparent` · family_chaos · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Join her team (55%, roll +0, hard)
- **B. Be her hype person (80%, roll +5)  ← chosen**
- C. Stage an intervention (80%, roll +5)
- D. Ask for a cut of her money (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **1 +5 = 6** → **Extreme failure** (Social, Health +2, Best friend +1, Online cult following +1, Second-hand car +1, Gym membership +1, Spider powers +2, Couch potato -1, Outgoing +1, Bickering -1, In high spirits +1, capped at ±5)

> You trip over a cable on a lap of honour and unplug Nana mid-final. She loses, the crowd boos you by name, and the whistle company drops you by text.

**Effects:** Social -10, Happiness -7  
**Daily life:** Wages Money +6; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Stress +1  
**Now:** Happiness 90 (-8) · Health 84 · Fitness 60 · Intelligence 60 · Social 62 (-11) · Stress 13 (+1) · Money 665 (-10)

🏃 **Activities: Sign up for an evening course** · 🎲 16 +2 = 18 → High success  
> You sign up, buy a very serious notebook and love the first class. The exam is in a few days.

**Effects:** Money -22, Stress +5, Intelligence +7 · follow-up `course_exam` on day 360

## Day 356 · Age 61 · Chef Florian Scorch Needs You
`celeb_chef_kitchen` · celebrity_encounters · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Cook something incredible (75%, roll +4)
- B. Free the lobster (80%, roll +5)
- C. Out-shout Florian (80%, roll +5)
- **D. Find the toilet (75%, roll +4)  ← chosen**
- E. 🎲 Let fate decide

🎲 **3 +4 = 7** → **Mild failure** (Stress +2, Best friend +1, In high spirits +1)

> The toilet you find is a decorative one in the middle of the set, and very much on camera.

**Effects:** Stress +5, Health -2  
**Daily life:** Wages Money +6; Clever at work Money +1; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -4, Intelligence -1  
**Now:** Happiness 89 (-1) · Health 84 · Fitness 60 · Intelligence 66 (-1) · Social 61 (-1) · Stress 23 (+5) · Money 634 (-9)

🌱 *🌧️ In a slump: 2 failures in a row. -1 to every roll until something works.*

## Day 357 · Age 61 · The Mascot of Defeat
`job_failing_mascot` · weird_jobs · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Do an inspirational dance (80%, roll +5)
- B. Start a fight with their mascot (75%, roll +4)
- C. Secretly coach the team (60%, roll +1)
- **D. Hide inside the costume (70%, roll +3)  ← chosen**

🎲 **20 +3 = 23** → **Extreme success** (Stress +2, Best friend +1, In a slump (2 in a row) -1, In high spirits +1)

> You sit so still for 90 minutes that a monk in the crowd asks to study with you. You get paid, plus a bonus for your 'aura'.

**Effects:** Stress -10, Money +12  
**Daily life:** Wages Money +6; Clever at work Money +1; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Intelligence -1, Stress +1, Fitness -1  
**Now:** Happiness 88 (-1) · Health 84 · Fitness 59 (-1) · Intelligence 65 (-1) · Social 60 (-1) · Stress 14 (-9) · Money 637 (+3)

🎂 *Birthday! Now 62.*

🌱 *The slump is over.*

## Day 358 · Age 62 · The Goose Remembers
`pet_goose_vendetta` · pets_and_animals · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Offer a peace loaf (80%, roll +5)
- B. Challenge it to a duel (65%, roll +2, hard, ☠️ deadly)
- **C. Hire a goose lawyer (75%, roll +4, costs 15)  ← chosen**
- D. Move to another town (75%, roll +4)

🎲 **11 +4 = 15** → **High success** (Money, Intelligence +2, Course certificate +1, Gaming PC +1, Very easily bored -2, Thrifty +1, In high spirits +1)

> Your lawyer, a very serious swan named Reginald, negotiates a settlement: you get your keys, the goose gets weekend visitation rights to your garden.

**Effects:** Money -15, Stress -7, Intelligence +5  
**Daily life:** Wages Money +6; Clever at work Money +1; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -3, Intelligence -1, Stress +2  
**Now:** Happiness 88 · Health 83 (-1) · Fitness 59 · Intelligence 69 (+4) · Social 59 (-1) · Stress 9 (-5) · Money 613 (-24)

## Day 359 · Age 62 · Professional Mattress Tester
`job_mattress_tester` · weird_jobs · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Sleep with total commitment (80%, roll +5)
- B. Write brutally honest reviews (65%, roll +2)
- **C. Bounce on every bed (80%, roll +5)  ← chosen**
- D. Unionise the display beds (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **4 +5 = 9** → **Mild failure** (Health, Happiness +2, Gym membership +1, Fancy kitchen +1, Spider powers +2, Very cheerful +2, Couch potato -1, In high spirits +1, capped at ±5)

> You bounce off a futon onto a waterbed, which bursts. You're fine, but the shop now has a small indoor lake.

**Effects:** Happiness -5, Health -2, Social -2  
**Daily life:** Wages Money +6; Clever at work Money +1; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +1; Everyday life Happiness -2, Intelligence -1, Stress +1  
**Now:** Happiness 84 (-4) · Health 82 (-1) · Fitness 59 · Intelligence 68 (-1) · Social 56 (-3) · Stress 10 (+1) · Money 604 (-9)

## Day 360 · Age 62 · Exam Night
`course_exam` · college · follow-up · Sharing a flat, income 6/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- **A. Revise all afternoon (65%, roll +2)  ← chosen**
- B. Wing it (80%, roll +5)

🎲 **1 +2 = 3** → **Extreme failure** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> You fall asleep on your notes and miss the exam completely. The tutor posts your certificate to someone else out of spite.

**Effects:** Stress +5, Happiness -7  
**Daily life:** Wages Money +6; Clever at work Money +1; Driven at work Money +1; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -1, Intelligence -1, Fitness -1  
**Now:** Happiness 79 (-5) · Health 82 · Fitness 58 (-1) · Intelligence 67 (-1) · Social 55 (-1) · Stress 15 (+5) · Money 595 (-9)

🌱 *🌧️ In a slump: 2 failures in a row. -1 to every roll until something works.*

🏃 **Activities: Ask for a pay rise** · 🎲 16 +4 = 20 → High success  
> Your boss nods slowly, says "fair enough" and gives you a raise. You walk out a little taller.

**Effects:** Stress +5, Happiness +5 · sets income = 8

## Day 361 · Age 62 · The Secret Gift Exchange
`season_festive_secret_gift` · seasonal · Sharing a flat, income 8/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

🐈‍⬛ *Omen: A black cat crossed the path (-1 to every roll)*

- A. Hunt down the perfect gift (75%, roll +4, costs 15)
- B. Regift something from the cupboard (65%, roll +2)
- C. Make something by hand (75%, roll +4)
- **D. Swap names with Casey (70%, roll +3)  ← chosen**

🎲 **18 +3 = 21** → **High success** (Best friend +1, Online cult following +1, Second-hand car +1, Outgoing +1, In a slump (2 in a row) -1, In high spirits +1, 🐈‍⬛ A black cat crossed the path -1)

> Casey agrees to trade names in return for a mince pie. You get an easy person and a festive season free of panic.

**Effects:** Stress -7, Social +5  
**Daily life:** Wages Money +8; Clever at work Money +1; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -2, Intelligence -1, Stress +1  
**Now:** Happiness 85 (+1) · Health 82 · Fitness 58 · Intelligence 66 (-1) · Social 59 (+4) · Stress 14 (-6) · Money 589 (-6)

🌱 *The slump is over.*

## Day 362 · Age 62 · The Parking Ticket Incident
`admin_parking_ticket_incident` · bureaucracy · Sharing a flat, income 8/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Pay the fine and apologise (75%, roll +4, costs 38)
- B. Take it to the United Councils (80%, roll +5)
- C. Declare your car independent (80%, roll +5)
- **D. Hide in the bakery (80%, roll +5)  ← chosen**

🎲 **15 +5 = 20** → **High success** (Stress, Health +2, Best friend +1, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1, capped at ±5)

> The diplomats eventually forget about you. The baker teaches you to make sourdough. You emerge months later, calm, wiser and smelling wonderful.

**Effects:** Stress -7, Health +5, Happiness +5  
**Daily life:** Wages Money +8; Clever at work Money +1; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4, Intelligence -1, Stress +2  
**Now:** Happiness 89 (+4) · Health 86 (+4) · Fitness 58 · Intelligence 65 (-1) · Social 58 (-1) · Stress 9 (-5) · Money 584 (-5)

## Day 363 · Age 62 · The Time Machine Microwave
`time_microwave` · time_travel · Sharing a flat, income 8/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Go back and fix a mistake (75%, roll +4)
- B. Check tomorrow's lottery numbers (75%, roll +4)
- C. Have a chat with past-you (80%, roll +5)
- **D. Unplug it immediately (80%, roll +5)  ← chosen**
- E. 🎲 Let fate decide

🎲 **15 +5 = 20** → **High success** (Stress +3, Best friend +1, In high spirits +1)

> You unplug it and pop back to the present with a small fizz. Your curry is perfectly reheated. You decide never to mention this to anyone.

**Effects:** Stress -7, Health +3 · flags time_traveller  
**Daily life:** Wages Money +8; Clever at work Money +1; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4, Intelligence -1, Stress +2, Fitness -1  
**Now:** Happiness 88 (-1) · Health 88 (+2) · Fitness 57 (-1) · Intelligence 64 (-1) · Social 57 (-1) · Stress 4 (-5) · Money 579 (-5)

🏃 **Activities: Quiet drinks with friends** · 🎲 15 +5 = 20 → High success  
> A lovely, easy evening with your favourite people. You feel properly caught up.

**Effects:** Social +5, Stress -5

## Day 364 · Age 62 · The Glowing Mushroom
`food_mystery_mushroom` · food_disasters · Sharing a flat, income 8/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Eat the whole thing (80%, roll +5)
- **B. Just give it a little lick (95%, roll +8, easy)  ← chosen**
- C. Sell it to a fancy restaurant (80%, roll +5)
- D. Put it back and walk away (80%, roll +5)

🎲 **11 +8 = 19** → **High success** (Health +3, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1, Easy option +3, capped at ±5)

> It fizzes on your tongue like sherbet and you feel clever and cheerful for the rest of the day.

**Effects:** Happiness +3, Intelligence +3  
**Daily life:** Wages Money +8; Clever at work Money +1; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4, Intelligence -1, Stress +3  
**Now:** Happiness 90 (+2) · Health 87 (-1) · Fitness 57 · Intelligence 66 (+2) · Social 61 (-1) · Stress 3 (+3) · Money 574 (-5)

🎂 *Birthday! Now 63.*

🌱 *🔥 On a roll! 4 high successes in a row: +1 to every roll until the streak breaks.*

## Day 365 · Age 63 · The Pigeon-Racing Scandal
`sport_pigeon_scandal` · sports_and_competitions · Sharing a flat, income 8/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Interrogate Sir Flapsworth (80%, roll +5)
- B. Go undercover as a pigeon (80%, roll +5)
- C. Ride the bus yourself (70%, roll +3)
- **D. Accept the bribe (80%, roll +5)  ← chosen**

🎲 **18 +5 = 23** → **High success** (Money, Social +1, Best friend +1, Online cult following +1, Second-hand car +1, Thrifty +1, Outgoing +1, On a roll (4 in a row) +1, In high spirits +1, capped at ±5)

> The treats are actually a bag of gold coins. You declare Sir Flapsworth innocent and retire to a nice flat with no pigeons.

**Effects:** Money +15, Stress -5  
**Daily life:** Wages Money +8; Clever at work Money +1; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4, Intelligence -1, Stress +3  
**Now:** Happiness 89 (-1) · Health 86 (-1) · Fitness 57 · Intelligence 65 (-1) · Social 60 (-1) · Stress 3 · Money 584 (+10)

## Day 366 · Age 63 · The Starter Has Started
`food_sentient_sourdough` · food_disasters · Sharing a flat, income 8/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- **A. Bake it immediately (80%, roll +5)  ← chosen**
- B. Adopt it as family (80%, roll +5)
- C. Enter it in a talent show (80%, roll +5)
- D. Flee the kitchen (80%, roll +5)

🎲 **5 +5 = 10** → **Mild success** (Health, Intelligence +2, Course certificate +1, Gaming PC +1, Gym membership +1, Spider powers +2, Very easily bored -2, Couch potato -1, On a roll (5 in a row) +1, In high spirits +1, capped at ±5)

> You get it into the oven, but only half of it. You have one magnificent loaf and a smaller, very angry starter living behind the bread bin.

**Effects:** Health +3, Happiness +3  
**Daily life:** Wages Money +8; Clever at work Money +1; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4, Intelligence -1, Stress +2, Fitness -1  
**Now:** Happiness 91 (+2) · Health 88 (+2) · Fitness 56 (-1) · Intelligence 64 (-1) · Social 59 (-1) · Stress 5 (+2) · Money 579 (-5)

🌱 *The winning streak is over.*

🏃 **Activities: Hunt for a better job** · 🎲 9 -1 = 8 → Mild failure  
> You sneak out for an interview and come back to find your boss sitting at your desk. Neither of you mentions it. No new job.

**Effects:** Stress +7, Happiness -2

## Day 367 · Age 63 · The Mascot of Defeat
`job_failing_mascot` · weird_jobs · Sharing a flat, income 8/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Do an inspirational dance (80%, roll +5)
- B. Start a fight with their mascot (80%, roll +5)
- **C. Secretly coach the team (65%, roll +2)  ← chosen**
- D. Hide inside the costume (80%, roll +5)

🎲 **18 +2 = 20** → **High success** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> Your tactic ('kick it towards the other goal') is revolutionary for this team. They draw 0-0 and the town holds a parade.

**Effects:** Intelligence +7, Social +5, Money +8  
**Daily life:** Wages Money +8; Clever at work Money +2; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4, Intelligence -1, Stress +1  
**Now:** Happiness 88 (-1) · Health 87 (-1) · Fitness 56 · Intelligence 70 (+6) · Social 63 (+4) · Stress 13 (+1) · Money 583 (+4)

## Day 368 · Age 63 · Grandma Goes Pro
`family_extreme_grandparent` · family_chaos · Sharing a flat, income 8/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

🍀 *Omen: A four-leaf clover (+2 to every roll)*

- A. Join her team (65%, roll +2, hard)
- B. Be her hype person (80%, roll +5)
- C. Stage an intervention (80%, roll +5)
- **D. Ask for a cut of her money (80%, roll +5)  ← chosen**

🎲 **2 +5 = 7** → **Mild failure** (Social, Money +1, Best friend +1, Online cult following +1, Second-hand car +1, Thrifty +1, Outgoing +1, Bickering -1, In high spirits +1, 🍀 A four-leaf clover +2, capped at ±5)

> Nana charges you a fiver for the cheek and reads your request out on stream. Her followers rate your audacity 'mid'.

**Effects:** Money -7, Happiness -2  
**Daily life:** Wages Money +8; Clever at work Money +2; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -3, Intelligence -1, Stress +1  
**Now:** Happiness 86 (-2) · Health 86 (-1) · Fitness 56 · Intelligence 69 (-1) · Social 62 (-1) · Stress 14 (+1) · Money 572 (-11)

## Day 369 · Age 63 · The Goose Remembers
`pet_goose_vendetta` · pets_and_animals · Sharing a flat, income 8/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- **A. Offer a peace loaf (80%, roll +5)  ← chosen**
- B. Challenge it to a duel (65%, roll +2, hard, ☠️ deadly)
- C. Hire a goose lawyer (75%, roll +4, costs 15)
- D. Move to another town (75%, roll +4)

🎲 **1 +5 = 6** → **Extreme failure** (Social, Happiness +2, Best friend +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Very cheerful +2, Outgoing +1, In high spirits +1, capped at ±5)

> The goose takes the loaf as an insult, hisses for a full minute and summons the rest of the pond. They eat your windscreen wipers.

**Effects:** Happiness -7, Stress +7  
**Daily life:** Wages Money +8; Clever at work Money +2; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -1, Intelligence -1, Fitness -1  
**Now:** Happiness 81 (-5) · Health 85 (-1) · Fitness 55 (-1) · Intelligence 68 (-1) · Social 61 (-1) · Stress 21 (+7) · Money 568 (-4)

🌱 *🌧️ In a slump: 2 failures in a row. -1 to every roll until something works.*

## Day 370 · Age 63 · Chef Florian Scorch Needs You
`celeb_chef_kitchen` · celebrity_encounters · Sharing a flat, income 8/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Cook something incredible (70%, roll +3)
- B. Free the lobster (75%, roll +4)
- C. Out-shout Florian (80%, roll +5)
- **D. Find the toilet (70%, roll +3)  ← chosen**

🎲 **10 +3 = 13** → **Mild success** (Stress +2, Best friend +1, In a slump (2 in a row) -1, In high spirits +1)

> You find the toilet, but the camera crew follows you. The lock holds. Just.

**Effects:** Stress -5, Health +2  
**Daily life:** Wages Money +8; Clever at work Money +1; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -2, Intelligence -1  
**Now:** Happiness 82 (+1) · Health 86 (+1) · Fitness 55 · Intelligence 67 (-1) · Social 60 (-1) · Stress 16 (-5) · Money 563 (-5)

🌱 *The slump is over.*

## Day 371 · Age 63 · The Worst Ghost in Britain
`ghost_bad_haunter` · supernatural · Sharing a flat, income 8/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Give him haunting lessons (80%, roll +5)
- B. Pretend to be terrified (80%, roll +5)
- C. Charge tourists to see him (80%, roll +5)
- **D. Introduce him to a dating app (80%, roll +5)  ← chosen**

🎲 **4 +5 = 9** → **Mild failure** (Social +1, Best friend +1, Online cult following +1, Second-hand car +1, Outgoing +1, In high spirits +1, capped at ±5)

> Gerald's date goes well until a séance at the library summons the date away. He's sad, but at least he's sad quietly now.

**Effects:** Happiness -5, Stress +2  
**Daily life:** Wages Money +8; Clever at work Money +1; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -1, Intelligence -1  
**Now:** Happiness 79 (-3) · Health 85 (-1) · Fitness 55 · Intelligence 66 (-1) · Social 59 (-1) · Stress 18 (+2) · Money 558 (-5)

🎂 *Birthday! Now 64.*

## Day 372 · Age 64 · The Wardrobe With Opinions
`ghost_possessed_wardrobe` · supernatural · Sharing a flat, income 8/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Let the ghost pick your outfit (80%, roll +5)
- B. Go out in your pyjamas (80%, roll +5)
- C. Argue with the wardrobe (60%, roll +1)
- **D. Buy a new, unhaunted wardrobe (70%, roll +3, costs 38)  ← chosen**

🎲 **3 +3 = 6** → **Mild failure** (Money, Intelligence +2, Course certificate +1, Gaming PC +1, Very easily bored -2, Thrifty +1)

> The new wardrobe is fine, but the ghost now haunts the instruction booklet. Every time you open it, it sighs at diagram four.

**Effects:** Money -38, Stress +5, Happiness -2  
**Daily life:** Wages Money +8; Clever at work Money +1; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -1, Intelligence -1, Fitness -1  
**Now:** Happiness 79 · Health 84 (-1) · Fitness 54 (-1) · Intelligence 65 (-1) · Social 58 (-1) · Stress 23 (+5) · Money 515 (-43)

🌱 *🌧️ In a slump: 2 failures in a row. -1 to every roll until something works.*

## Day 373 · Age 64 · The Pigeon-Racing Scandal
`sport_pigeon_scandal` · sports_and_competitions · Sharing a flat, income 8/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

🌠 *Omen: A shooting star granted a wish (+5 to every roll)*

- A. Interrogate Sir Flapsworth (85%, roll +6)
- **B. Go undercover as a pigeon (95%, roll +10)  ← chosen**
- C. Ride the bus yourself (80%, roll +5)
- D. Accept the bribe (95%, roll +10)
- E. 🎲 Let fate decide

🎲 **6 +10 = 16** → **High success** (Social, Health +1, Best friend +1, Online cult following +1, Second-hand car +1, Gym membership +1, Spider powers +2, Couch potato -1, Outgoing +1, In a slump (2 in a row) -1, ⚡ 🌠 A shooting star granted a wish +5, capped at ±5)

> The flock accepts you as one of their own. You uncover a vast bus-pass forgery ring and become a local legend.

**Effects:** Happiness +10, Social +7  
**Daily life:** Wages Money +8; Clever at work Money +1; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4, Intelligence -1  
**Now:** Happiness 88 (+9) · Health 83 (-1) · Fitness 54 · Intelligence 64 (-1) · Social 64 (+6) · Stress 23 · Money 510 (-5)

🌱 *The slump is over.*

## Day 374 · Age 64 · The Very Nice Neighbour
`neighbour_too_friendly` · neighbours · Sharing a flat, income 8/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Confront him directly (80%, roll +5)
- **B. Out-nice him (80%, roll +5)  ← chosen**
- C. Investigate at night (80%, roll +5)
- D. Just enjoy the casseroles (75%, roll +4)

🎲 **6 +5 = 11** → **Mild success** (Social, Happiness +2, Best friend +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Very cheerful +2, Outgoing +1, In high spirits +1, capped at ±5)

> The street warms up, but Barnaby keeps winning. Every cake you bake comes back as two cakes and a card. Lovely, if exhausting.

**Effects:** Social +5, Happiness +3  
**Daily life:** Wages Money +8; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4, Intelligence -1  
**Now:** Happiness 90 (+2) · Health 82 (-1) · Fitness 54 · Intelligence 63 (-1) · Social 68 (+4) · Stress 23 · Money 504 (-6)

## Day 375 · Age 64 · The Witch's Parking Space
`frog_witch_parking` · frog · Sharing a flat, income 8/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

🧦 *Omen: Lucky socks day (+1 to every roll)*

- A. Move the car straight away (95%, roll +8, easy)
- B. Argue about the signage (55%, roll +0, hard)
- C. Offer to carry her shopping (80%, roll +5)
- **D. Drive off immediately (80%, roll +5)  ← chosen**
- E. 🎲 Let fate decide

🎲 **9 +5 = 14** → **Mild success** (Stress +2, Best friend +1, In high spirits +1, 🧦 Lucky socks day +1)

> You get away, but the spell clips your aerial. It's now a small reed that only picks up one station: frog radio.

**Effects:** Stress -2  
**Daily life:** Wages Money +8; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4, Intelligence -1, Fitness -1  
**Now:** Happiness 89 (-1) · Health 81 (-1) · Fitness 53 (-1) · Intelligence 62 (-1) · Social 67 (-1) · Stress 21 (-2) · Money 498 (-6)

## Day 376 · Age 64 · Chef Florian Scorch Needs You
`celeb_chef_kitchen` · celebrity_encounters · Sharing a flat, income 8/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Cook something incredible (70%, roll +3)
- B. Free the lobster (80%, roll +5)
- **C. Out-shout Florian (80%, roll +5)  ← chosen**
- D. Find the toilet (75%, roll +4)

🎲 **2 +5 = 7** → **Mild failure** (Social, Health +2, Best friend +1, Online cult following +1, Second-hand car +1, Gym membership +1, Spider powers +2, Couch potato -1, Outgoing +1, In high spirits +1, capped at ±5)

> You manage one good shout before coughing. Florian laughs, and the producer cuts to an advert.

**Effects:** Social -5, Happiness -3, Stress +2  
**Daily life:** Wages Money +8; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -3, Intelligence -1  
**Now:** Happiness 86 (-3) · Health 80 (-1) · Fitness 53 · Intelligence 61 (-1) · Social 61 (-6) · Stress 23 (+2) · Money 492 (-6)

## Day 377 · Age 64 · Great-Aunt Mildred's Trifle
`food_cursed_trifle` · food_disasters · Sharing a flat, income 8/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Follow it exactly (80%, roll +5)
- B. Skip the chanting (75%, roll +4)
- C. Improve the recipe (65%, roll +2)
- **D. Buy one and lie (80%, roll +5, costs 8)  ← chosen**

🎲 **14 +5 = 19** → **High success** (Social, Money +1, Best friend +1, Online cult following +1, Second-hand car +1, Thrifty +1, Outgoing +1, In high spirits +1, capped at ±5)

> Everyone compliments your 'family recipe'. You accept with a modest smile. Your secret is safe.

**Effects:** Money -8, Social +7, Stress -5  
**Daily life:** Wages Money +8; Driven at work Money +2; Rent and bills Money -5; Treats and lifestyle Money -3; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -3, Intelligence -1  
**Now:** Happiness 86 · Health 79 (-1) · Fitness 53 · Intelligence 60 (-1) · Social 67 (+6) · Stress 18 (-5) · Money 479 (-13)

🏃 **Activities: Sign up for an evening course** · 🎲 14 +2 = 16 → High success  
> You sign up, buy a very serious notebook and love the first class. The exam is in a few days.

**Effects:** Money -22, Stress +5, Intelligence +7 · follow-up `course_exam` on day 382

## Day 378 · Age 64 · The Big Promotion
`work_promotion` · work · Sharing a flat, income 8/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Present a brilliant plan (65%, roll +2)
- B. Out-schmooze Derek (80%, roll +5)
- C. Let Derek have it (75%, roll +4)
- **D. Threaten to quit (80%, roll +5)  ← chosen**

🎲 **12 +5 = 17** → **High success** (Intelligence, Social +1, Best friend +1, Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2, Outgoing +1, In high spirits +1, capped at ±5)

> They panic and double your raise. You're now the most expensive person on your floor.

**Effects:** Stress +7, Happiness +7 · sets income = 16  
**Daily life:** Wages Money +16; Clever at work Money +3; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -3; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Intelligence -1, Fitness -1  
**Now:** Happiness 92 (+6) · Health 79 · Fitness 52 (-1) · Intelligence 66 (-1) · Social 66 (-1) · Stress 30 (+7) · Money 464 (+7)
**Life change:** Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

🎂 *Birthday! Now 65. A new stage of life: Senior.*

🏃 **Activities: Study at the library** · 🎲 8 +2 = 10 → Mild success  
> You learn quite a lot, mostly about the man at the next table who reads with his lips moving.

**Effects:** Intelligence +2, Stress -1

## Day 379 · Age 65 · The Glowing Mushroom
`food_mystery_mushroom` · food_disasters · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- **A. Eat the whole thing (80%, roll +5)  ← chosen**
- B. Just give it a little lick (95%, roll +8, easy)
- C. Sell it to a fancy restaurant (80%, roll +5)
- D. Put it back and walk away (70%, roll +3)

🎲 **12 +5 = 17** → **High success** (Health +2, Gym membership +1, Spider powers +2, Couch potato -1, In high spirits +1)

> It tastes of pepper and lightning. You feel sharper, happier, and you can suddenly do the crossword in pen.

**Effects:** Intelligence +7, Happiness +5  
**Daily life:** Wages Money +16; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -3; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -5, Intelligence -2  
**Now:** Happiness 95 (+3) · Health 78 (-1) · Fitness 52 · Intelligence 73 (+5) · Social 65 (-1) · Stress 29 · Money 472 (+8)

## Day 380 · Age 65 · The Volcano Wing Challenge
`food_chilli_contest` · food_disasters · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Eat all twelve wings (65%, roll +2, hard, ☠️ deadly)
- **B. Smuggle in a pint of milk (70%, roll +3)  ← chosen**
- C. Bribe the chef (80%, roll +5, costs 15)
- D. Become the commentator (80%, roll +5)

🎲 **17 +3 = 20** → **High success** (Intelligence +2, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> You sip discreetly between wings and finish a respectable second place. Nobody suspects a thing.

**Effects:** Social +7, Happiness +7  
**Daily life:** Wages Money +16; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -3; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -1, Intelligence -1  
**Now:** Happiness 98 (+3) · Health 78 · Fitness 52 · Intelligence 72 (-1) · Social 70 (+5) · Stress 29 · Money 480 (+8)

🌱 *🔥 On a roll! 4 high successes in a row: +1 to every roll until the streak breaks.*

## Day 381 · Age 65 · Your Future Is Now (Your Job)
`job_fortune_cookie_writer` · weird_jobs · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- **A. Write genuinely wise fortunes (70%, roll +3)  ← chosen**
- B. Make the fortunes oddly specific (80%, roll +5)
- C. Copy-paste 'Help, I'm trapped' (75%, roll +4)
- D. Hide a treasure map in them (80%, roll +5)

🎲 **16 +3 = 19** → **High success** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, On a roll (4 in a row) +1, In high spirits +1)

> Your fortunes are so profound that people start framing them. A philosophy professor cites 'You will find what you seek, probably under the sofa' in a lecture.

**Effects:** Intelligence +7, Happiness +7, Money +8  
**Daily life:** Wages Money +16; Clever at work Money +5; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Intelligence -2, Fitness -1  
**Now:** Happiness 98 · Health 78 · Fitness 51 (-1) · Intelligence 77 (+5) · Social 69 (-1) · Stress 29 · Money 496 (+16)

## Day 382 · Age 65 · Exam Night
`course_exam` · college · follow-up · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

🐈‍⬛ *Omen: A black cat crossed the path (-1 to every roll)*

- **A. Revise all afternoon (70%, roll +3)  ← chosen**
- B. Wing it (80%, roll +5)

🎲 **5 +3 = 8** → **Mild failure** (Intelligence +2, Course certificate +1, Gaming PC +1, Very easily bored -2, On a roll (5 in a row) +1, In high spirits +1, 🐈‍⬛ A black cat crossed the path -1)

> You revised the wrong chapter with great care. You fail by two marks and the gold sticker stays in the tutor's drawer.

**Effects:** Stress +5, Happiness -2  
**Daily life:** Wages Money +16; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Intelligence -2  
**Now:** Happiness 94 (-4) · Health 78 · Fitness 51 · Intelligence 75 (-2) · Social 68 (-1) · Stress 34 (+5) · Money 503 (+7)

🌱 *The winning streak is over.*

## Day 383 · Age 65 · Bright Sparks
`invent_pitch_show` · inventions · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- **A. Give a dramatic demonstration (65%, roll +2, hard)  ← chosen**
- B. Show them the numbers (70%, roll +3)
- C. Pitch a completely new idea (80%, roll +5)
- D. Refuse all offers on principle (80%, roll +5)

🎲 **5 +2 = 7** → **Mild failure** (Social, Happiness +2, Best friend +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Very cheerful +2, Outgoing +1, In high spirits +1, Hard option -3, capped at ±5)

> The fan stalls, the sandwich falls out and you finish the pitch holding a soggy slice of cheese. No deal, and you pay for the carpet cleaning.

**Effects:** Stress +5, Money -11, Happiness -2  
**Daily life:** Wages Money +16; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Intelligence -2  
**Now:** Happiness 91 (-3) · Health 78 · Fitness 51 · Intelligence 73 (-2) · Social 67 (-1) · Stress 39 (+5) · Money 499 (-4)

🎂 *Birthday! Now 66.*

🌱 *🌧️ In a slump: 2 failures in a row. -1 to every roll until something works.*

🏃 **Activities: Train with your membership** · 🎲 20 +0 = 20 → Extreme success  
> You walk in like you own the place, and by the end of the session the regulars think you might. A new personal best on every machine.

**Effects:** Fitness +10, Stress -7 · flags gym_regular

## Day 384 · Age 66 · The Perpetual Motion Machine
`invent_perpetual_motion` · inventions · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

🧦 *Omen: Lucky socks day (+1 to every roll)*

- A. Switch it on properly (55%, roll +0, hard)
- B. Patent it first (70%, roll +3, costs 15)
- **C. Show it to Casey (80%, roll +5)  ← chosen**
- D. Smash it with a hammer (70%, roll +3)

🎲 **4 +5 = 9** → **Mild failure** (Social +1, Best friend +1, Online cult following +1, Second-hand car +1, Outgoing +1, In a slump (2 in a row) -1, In high spirits +1, 🧦 Lucky socks day +1, capped at ±5)

> The machine stops the moment Casey looks at it, then starts again as they leave. Nobody believes you.

**Effects:** Social -3  
**Daily life:** Wages Money +16; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4, Intelligence -1, Fitness -1  
**Now:** Happiness 90 (-1) · Health 77 (-1) · Fitness 60 (-1) · Intelligence 72 (-1) · Social 63 (-4) · Stress 32 · Money 506 (+7)

🏃 **Activities: Go for a run** · 🎲 12 +3 = 15 → High success  
> A lovely run. Your lungs burn, the park is beautiful and you get home feeling brand new.

**Effects:** Fitness +5, Happiness +5

## Day 385 · Age 66 · The Great Cheese Chase
`sport_cheese_chase` · sports_and_competitions · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

🪞 *Omen: A mirror broke this morning (-2 to every roll)*

- A. Sprint after the cheese (50%, roll -1, hard, ☠️ deadly)
- B. Roll down like a log (70%, roll +3)
- C. Bring a snowboard (65%, roll +2)
- **D. Run the cheese betting stall (75%, roll +4, easy)  ← chosen**
- E. 🎲 Let fate decide

🎲 **20 +4 = 24** → **Extreme success** (Money, Intelligence +2, Course certificate +1, Gaming PC +1, Very easily bored -2, Thrifty +1, In a slump (3 in a row) -1, In high spirits +1, 🪞 A mirror broke this morning -2, Easy option +3)

> The council asks you to run the book every year. You go home with a bulging cash box and a free wheel of cheese.

**Effects:** Money +16, Stress -5  
**Daily life:** Wages Money +16; Clever at work Money +4; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4, Intelligence -1  
**Now:** Happiness 94 (-1) · Health 76 (-1) · Fitness 65 · Intelligence 71 (-1) · Social 62 (-1) · Stress 27 (-5) · Money 529 (+23)

🌱 *The slump is over.*

## Day 386 · Age 66 · The Pigeon-Racing Scandal
`sport_pigeon_scandal` · sports_and_competitions · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Interrogate Sir Flapsworth (70%, roll +3)
- B. Go undercover as a pigeon (80%, roll +5)
- C. Ride the bus yourself (65%, roll +2)
- **D. Accept the bribe (80%, roll +5)  ← chosen**
- E. 🎲 Let fate decide

🎲 **5 +5 = 10** → **Mild success** (Money, Social +1, Best friend +1, Online cult following +1, Second-hand car +1, Thrifty +1, Outgoing +1, In high spirits +1, capped at ±5)

> The bag holds a few coins and a lot of seeds. You declare Sir Flapsworth innocent and spend a week picking seeds out of your pockets.

**Effects:** Money +7, Stress -2  
**Daily life:** Wages Money +16; Clever at work Money +3; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Intelligence -1  
**Now:** Happiness 93 (-1) · Health 76 · Fitness 65 · Intelligence 70 (-1) · Social 61 (-1) · Stress 25 (-2) · Money 542 (+13)

## Day 387 · Age 66 · The Great Spoon Debate
`net_spoon_war` · internet_fame · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

🪞 *Omen: A mirror broke this morning (-2 to every roll)*

- **A. Write a 40-page rebuttal (55%, roll +0)  ← chosen**
- B. Challenge them to a soup-off (60%, roll +1, hard)
- C. Switch to chopsticks (70%, roll +3)
- D. Log off and go outside (65%, roll +2)

🎲 **7 +0 = 7** → **Mild failure** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1, 🪞 A mirror broke this morning -2)

> Your rebuttal is excellent but has a typo on page one: 'spoom'. The thread is now entirely about the spoom.

**Effects:** Stress +5, Intelligence -5, Happiness -3  
**Daily life:** Wages Money +16; Clever at work Money +2; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Intelligence -1, Fitness -1  
**Now:** Happiness 89 (-4) · Health 76 · Fitness 64 (-1) · Intelligence 64 (-6) · Social 60 (-1) · Stress 30 (+5) · Money 547 (+5)

## Day 388 · Age 66 · The Hedge War
`neighbour_hedge_war` · neighbours · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- **A. Retaliate with topiary (75%, roll +4)  ← chosen**
- B. Invite Clive round for tea (80%, roll +5)
- C. Escalate to the residents' committee (80%, roll +5)
- D. Lean into it (80%, roll +5)

🎲 **11 +4 = 15** → **High success** (Intelligence, Health +1, Course certificate +1, Gaming PC +1, Gym membership +1, Spider powers +2, Very easily bored -2, Couch potato -1, In high spirits +1)

> You sculpt your side into a majestic Clive falling into a pond. Tourists start visiting. The council gives you both an award.

**Effects:** Stress +3, Happiness +10, Social +7  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Intelligence -1  
**Now:** Happiness 97 (+8) · Health 76 · Fitness 64 · Intelligence 63 (-1) · Social 66 (+6) · Stress 33 (+3) · Money 550 (+3)

🎂 *Birthday! Now 67.*

## Day 389 · Age 67 · The Cursed Car Boot Bargain
`super_car_boot_curse` · supernatural · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- **A. Sell it at the next car boot (80%, roll +5)  ← chosen**
- B. Hire an exorcist (80%, roll +5, costs 22)
- C. Befriend the clown (80%, roll +5)
- D. Read the small print (65%, roll +2)

🎲 **18 +5 = 23** → **High success** (Social, Money +2, Best friend +1, Online cult following +1, Second-hand car +1, Thrifty +1, Outgoing +1, In high spirits +1, capped at ±5)

> A man buys it for £2, making you a 300% profit. You feel a little guilty, but mostly you feel like a business genius.

**Effects:** Money +8, Stress -7  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -5, Intelligence -1  
**Now:** Happiness 95 (-2) · Health 75 (-1) · Fitness 64 · Intelligence 62 (-1) · Social 65 (-1) · Stress 26 (-7) · Money 561 (+11)

## Day 390 · Age 67 · Famous Overnight
`net_overnight_celebrity` · internet_fame · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- **A. Go live and lean into it (80%, roll +5)  ← chosen**
- B. Delete every app (75%, roll +4)
- C. Sell merch immediately (65%, roll +2)
- D. Post a humble explanation (80%, roll +5)

🎲 **10 +5 = 15** → **High success** (Social +1, Best friend +1, Online cult following +1, Second-hand car +1, Outgoing +1, In high spirits +1, capped at ±5)

> Your stream is charming, chaotic and watched by millions. You're the main character of the internet for a week.

**Effects:** Social +10, Happiness +7  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -1, Intelligence -1, Fitness -1  
**Now:** Happiness 98 (+3) · Health 75 · Fitness 63 (-1) · Intelligence 61 (-1) · Social 73 (+8) · Stress 26 · Money 564 (+3)

## Day 391 · Age 67 · The Starter Has Started
`food_sentient_sourdough` · food_disasters · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Bake it immediately (75%, roll +4)
- B. Adopt it as family (80%, roll +5)
- C. Enter it in a talent show (80%, roll +5)
- **D. Flee the kitchen (75%, roll +4)  ← chosen**
- E. 🎲 Let fate decide

🎲 **19 +4 = 23** → **High success** (Stress +2, Best friend +1, In high spirits +1)

> You seal the kitchen and live happily on takeaway. Sometimes you hear it singing in there. It seems content.

**Effects:** Stress -7, Happiness +3  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -4; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -1, Intelligence -1  
**Now:** Happiness 98 · Health 75 · Fitness 63 · Intelligence 60 (-1) · Social 71 (-2) · Stress 19 (-7) · Money 567 (+3)

🌱 *🔥 On a roll! 4 high successes in a row: +1 to every roll until the streak breaks.*

## Day 392 · Age 67 · The Sneeze Heard Round the World
`net_viral_sneeze` · internet_fame · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Become the Sneeze Person (65%, roll +2, hard)
- **B. Sign with the cereal company (70%, roll +3)  ← chosen**
- C. Delete everything and hide (80%, roll +5)
- D. Claim the fan did it (80%, roll +5)

🎲 **17 +3 = 20** → **High success** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, On a roll (4 in a row) +1, In high spirits +1)

> You star in an advert for Crunch Comets, sneezing a perfect spoonful into a bowl. The cheque is enormous.

**Effects:** Money +22, Stress -5  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -1, Stress +1  
**Now:** Happiness 96 (-2) · Health 75 · Fitness 63 · Intelligence 60 · Social 69 (-2) · Stress 15 (-4) · Money 591 (+24)

## Day 393 · Age 67 · You Are Not Kaz Moonbeam
`celeb_mistaken_pop_star` · celebrity_encounters · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- **A. Perform the show (80%, roll +5)  ← chosen**
- B. Mime and let backup do it (95%, roll +8, easy)
- C. Tell the truth (80%, roll +5)
- D. Swap places with the real Kaz (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **15 +5 = 20** → **High success** (Social, Happiness +2, Best friend +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Very cheerful +2, Outgoing +1, On a roll (5 in a row) +1, In high spirits +1, capped at ±5)

> You belt out a song you're inventing on the spot called 'Baked Beans of Love'. The crowd goes wild. It tops the charts by Tuesday.

**Effects:** Stress +7, Happiness +10, Social +10, Money +8  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -2, Fitness -1  
**Now:** Happiness 98 (+2) · Health 75 · Fitness 62 (-1) · Intelligence 60 · Social 76 (+7) · Stress 22 (+7) · Money 601 (+10)

🎂 *Birthday! Now 68.*

## Day 394 · Age 68 · The Body Double
`celeb_body_double` · celebrity_encounters · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Do the helicopter stunt (65%, roll +2, hard, ☠️ deadly)
- **B. Do his chat show interview (80%, roll +5)  ← chosen**
- C. Attend his family birthday (80%, roll +5)
- D. Turn it down (80%, roll +5)

🎲 **2 +5 = 7** → **Mild failure** (Social, Intelligence +1, Best friend +1, Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2, Outgoing +1, On a roll (6 in a row) +1, In high spirits +1, capped at ±5)

> You describe the ending, then a different ending, then a third. The audience is baffled and Rex's agent sends a stern email.

**Effects:** Money -7, Social -3  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -5, Social -1  
**Now:** Happiness 96 (-2) · Health 74 (-1) · Fitness 62 · Intelligence 60 · Social 71 (-5) · Stress 22 · Money 596 (-5)

🌱 *The winning streak is over.*

🏃 **Activities: Go for a run** · 🎲 20 +4 = 24 → Extreme success  
> You run further than ever, a passing jogger nods at you with respect and a dog runs alongside for a mile. Pure joy.

**Effects:** Fitness +7, Happiness +7

## Day 395 · Age 68 · The Great Spoon Debate
`net_spoon_war` · internet_fame · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Write a 40-page rebuttal (65%, roll +2)
- B. Challenge them to a soup-off (65%, roll +2, hard)
- **C. Switch to chopsticks (75%, roll +4)  ← chosen**
- D. Log off and go outside (75%, roll +4)
- E. 🎲 Let fate decide

🎲 **6 +4 = 10** → **Mild success** (Intelligence, Health +1, Course certificate +1, Gaming PC +1, Gym membership +1, Spider powers +2, Very easily bored -2, Couch potato -1, In high spirits +1)

> You finish with chopsticks, but it takes nine hours and the soup is stone cold. The internet calls you 'a legend, technically'.

**Effects:** Social +3, Happiness +3  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -5, Social -1  
**Now:** Happiness 98 (-2) · Health 73 (-1) · Fitness 69 · Intelligence 60 · Social 72 (+1) · Stress 22 · Money 598 (+2)

## Day 396 · Age 68 · The Starter Has Started
`food_sentient_sourdough` · food_disasters · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Bake it immediately (75%, roll +4)
- **B. Adopt it as family (80%, roll +5)  ← chosen**
- C. Enter it in a talent show (80%, roll +5)
- D. Flee the kitchen (75%, roll +4)

🎲 **8 +5 = 13** → **Mild success** (Happiness, Stress +3, Best friend +1, Fancy kitchen +1, Very cheerful +2, In high spirits +1, capped at ±5)

> Doughreen is lovely, but grows a bit every time you hug it. Your hallway is now mostly Doughreen.

**Effects:** Happiness +5, Stress -3  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -1, Fitness -1  
**Now:** Happiness 98 · Health 73 · Fitness 68 (-1) · Intelligence 60 · Social 70 (-2) · Stress 19 (-3) · Money 600 (+2)

## Day 397 · Age 68 · The Parrot Will See You Now
`job_parrot_interview` · weird_jobs · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Answer every question seriously (70%, roll +3)
- B. Squawk back at him (80%, roll +5)
- **C. Bribe him with a cracker (80%, roll +5)  ← chosen**
- D. Ask who's interviewing who (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **10 +5 = 15** → **High success** (Money +3, Thrifty +1, In high spirits +1)

> Mr Pickles accepts the cracker and stamps your application with his foot. You start Monday. You suspect this is how the CEO got hired too.

**Effects:** Money +15, Stress -5  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Stress +1  
**Now:** Happiness 96 (-2) · Health 73 · Fitness 68 · Intelligence 60 · Social 69 (-1) · Stress 15 (-4) · Money 617 (+17)

🏃 **Activities: Quiet drinks with friends** · 🎲 8 +5 = 13 → Mild success  
> A nice evening, though one friend spent an hour talking about their new air fryer. You know a lot about air fryers now.

**Effects:** Social +2, Stress -2

## Day 398 · Age 68 · The Great Reunion Cook-Off
`family_reunion_cookoff` · family_chaos · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Cook your signature dish (70%, roll +3)
- **B. Sabotage the competition (80%, roll +5)  ← chosen**
- C. Volunteer as judge (80%, roll +5)
- D. Order a takeaway (80%, roll +5, costs 15)
- E. 🎲 Let fate decide

🎲 **6 +5 = 11** → **Mild success** (Intelligence, Social +1, Best friend +1, Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2, Outgoing +1, Bickering -1, In high spirits +1)

> You win, but you accidentally salted your own dish too. You lift the trophy with a very dry mouth and drink an entire jug of squash.

**Effects:** Happiness +3, Money +4, Stress -2  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -1, Stress +1  
**Now:** Happiness 97 (+1) · Health 73 · Fitness 68 · Intelligence 60 · Social 69 (-2) · Stress 12 (-1) · Money 623 (+6)

🎂 *Birthday! Now 69.*

## Day 399 · Age 69 · The Vet Bill
`pet_vet_bill` · pets_and_animals · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- **A. Rush to the emergency vet (95%, roll +8, easy, costs 22)  ← chosen**
- B. Wait and see (80%, roll +5)
- C. Pet insurance claim (65%, roll +2)
- D. Make it famous (65%, roll +2, hard)

🎲 **11 +8 = 19** → **High success** (Social +1, Best friend +1, Online cult following +1, Second-hand car +1, Outgoing +1, In high spirits +1, Easy option +3, capped at ±5)

> The vet retrieves everything and hands you the duck in a little bag. Toast is fine and completely unrepentant.

**Effects:** Money -22, Stress -5  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -5, Stress +2, Fitness -1  
**Now:** Happiness 95 (-2) · Health 72 (-1) · Fitness 67 (-1) · Intelligence 60 · Social 68 (-1) · Stress 9 (-3) · Money 603 (-20)

🏃 **Activities: Go for a run** · 🎲 7 +4 = 11 → Mild success  
> You run to the end of the road and walk back, but you did run. Technically.

**Effects:** Fitness +2, Happiness +2

## Day 400 · Age 69 · The Great Spoon Debate
`net_spoon_war` · internet_fame · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- **A. Write a 40-page rebuttal (65%, roll +2)  ← chosen**
- B. Challenge them to a soup-off (65%, roll +2, hard)
- C. Switch to chopsticks (75%, roll +4)
- D. Log off and go outside (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **10 +2 = 12** → **Mild success** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> Your essay wins the argument, but only on page 39. Nobody reads that far except SoupLord, who quietly concedes and goes to bed.

**Effects:** Stress +5, Intelligence +5, Happiness +3  
**Daily life:** Wages Money +16; Clever at work Money +2; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Intelligence -1, Stress +1  
**Now:** Happiness 98 (+1) · Health 72 · Fitness 69 · Intelligence 64 (+4) · Social 67 (-1) · Stress 15 (+6) · Money 607 (+4)

## Day 401 · Age 69 · Snowed In (Literally)
`season_festive_snow_globe` · seasonal · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

🌈 *Omen: A double rainbow (+1 to every roll)*

- A. Shake your way out (80%, roll +5)
- B. Befriend the tiny snowman (80%, roll +5)
- **C. Wave for help (80%, roll +5)  ← chosen**
- D. Enjoy the snow globe life (80%, roll +5)

🎲 **3 +5 = 8** → **Mild failure** (Social, Stress +2, Best friend +2, Online cult following +1, Second-hand car +1, Outgoing +1, In high spirits +1, 🌈 A double rainbow +1, capped at ±5)

> People do notice you, but they think you're a clever animatronic. A crowd gathers to film you. You're out by evening and a minor internet meme.

**Effects:** Stress +5  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Intelligence -1  
**Now:** Happiness 96 (-2) · Health 72 · Fitness 69 · Intelligence 63 (-1) · Social 66 (-1) · Stress 20 (+5) · Money 609 (+2)

🏃 **Activities: Go for a run** · 🎲 18 +4 = 22 → High success  
> A lovely run. Your lungs burn, the park is beautiful and you get home feeling brand new.

**Effects:** Fitness +5, Happiness +5

## Day 402 · Age 69 · The Sentient Toaster
`invent_sentient_toaster` · inventions · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Negotiate a fair contract (80%, roll +5)
- **B. Unplug it (80%, roll +5)  ← chosen**
- C. Put it on the internet (80%, roll +5)
- D. Teach it philosophy (65%, roll +2)

🎲 **15 +5 = 20** → **High success** (Health, Stress +2, Best friend +1, Gym membership +1, Spider powers +2, Couch potato -1, In great shape +1, In high spirits +1, capped at ±5)

> You unplug Crumbles and plug it back in. It now has the personality of a slightly sleepy golden retriever, and just says "toast?" happily at you all day.

**Effects:** Stress -7, Health +5  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -5, Intelligence -1, Stress +1, Fitness -1  
**Now:** Happiness 98 (-2) · Health 76 (+4) · Fitness 73 (-1) · Intelligence 62 (-1) · Social 65 (-1) · Stress 14 (-6) · Money 611 (+2)

🏃 **Activities: Train with your membership** · 🎲 7 +3 = 10 → Mild success  
> A decent workout, cut short when someone takes your favourite bench and refuses to make eye contact.

**Effects:** Fitness +3, Stress -2 · flags gym_regular

## Day 403 · Age 69 · The Hedge War
`neighbour_hedge_war` · neighbours · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

💥 *Omen: Every mirror in town broke at once (-4 to every roll)*

- A. Retaliate with topiary (60%, roll +1)
- B. Invite Clive round for tea (60%, roll +1)
- **C. Escalate to the residents' committee (60%, roll +1)  ← chosen**
- D. Lean into it (60%, roll +1)

🎲 **10 +1 = 11** → **Mild success** (Intelligence, Social +1, Best friend +1, Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2, Outgoing +1, In high spirits +1, ⚡ 💥 Every mirror in town broke at once -4, capped at ±5)

> The committee rules in your favour, but Clive only has to add a hanky. Hedge you now picks its nose more politely.

**Effects:** Stress -3, Happiness +3  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -5, Intelligence -1, Stress +1, Fitness -1  
**Now:** Happiness 98 · Health 75 (-1) · Fitness 75 (-1) · Intelligence 61 (-1) · Social 64 (-1) · Stress 10 (-2) · Money 613 (+2)

🎂 *Birthday! Now 70.*

🏃 **Activities: Sign up for an evening course** · 🎲 1 +2 = 3 → Extreme failure  
> You set fire to the pottery wheel on day one. Nobody knew that was possible. You are politely asked not to come back.

**Effects:** Money -22, Stress +5, Happiness -7

## Day 404 · Age 70 · The Secret Gift Exchange
`season_festive_secret_gift` · seasonal · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

🥠 *Omen: An ominous fortune cookie (-1 to every roll)*

- A. Hunt down the perfect gift (80%, roll +5, costs 15)
- B. Regift something from the cupboard (70%, roll +3)
- C. Make something by hand (80%, roll +5)
- **D. Swap names with Casey (80%, roll +5)  ← chosen**

🎲 **2 +5 = 7** → **Mild failure** (Social +1, Best friend +1, Online cult following +1, Second-hand car +1, Outgoing +1, In high spirits +1, 🥠 An ominous fortune cookie -1)

> Casey swaps, but the new name is the organiser. You now have to buy a gift for the strictest person in December.

**Effects:** Social -3, Stress +2  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -4, Intelligence -1, Fitness -1  
**Now:** Happiness 90 (-1) · Health 74 (-1) · Fitness 74 (-1) · Intelligence 60 (-1) · Social 60 (-4) · Stress 17 (+2) · Money 593 (+2)

## Day 405 · Age 70 · The Great Reunion Cook-Off
`family_reunion_cookoff` · family_chaos · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- **A. Cook your signature dish (65%, roll +2)  ← chosen**
- B. Sabotage the competition (80%, roll +5)
- C. Volunteer as judge (80%, roll +5)
- D. Order a takeaway (75%, roll +4, costs 15)

🎲 **7 +2 = 9** → **Mild failure** (Intelligence, Stress +1, Best friend +1, Course certificate +1, Gaming PC +1, Very easily bored -2, Bickering -1, In high spirits +1)

> Your dish is mostly cooked, apart from the middle, which is mostly frozen. The judges give you a polite 'participation' sticker.

**Effects:** Happiness -5, Social -3  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -3, Fitness -1  
**Now:** Happiness 85 (-5) · Health 73 (-1) · Fitness 73 (-1) · Intelligence 60 · Social 56 (-4) · Stress 17 · Money 595 (+2)

🌱 *🌧️ In a slump: 2 failures in a row. -1 to every roll until something works.*

🏃 **Activities: A big night out** · 🎲 1 +4 = 5 → Extreme failure  
> You end up on stage in a talent contest you didn't enter, doing a dance you didn't know you knew. Nobody will tell you how it ended.

**Effects:** Money -15, Happiness -7 · follow-up `night_out_morning_after` on day 407

## Day 406 · Age 70 · Bright Sparks
`invent_pitch_show` · inventions · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- **A. Give a dramatic demonstration (65%, roll +2, hard)  ← chosen**
- B. Show them the numbers (55%, roll +0)
- C. Pitch a completely new idea (80%, roll +5)
- D. Refuse all offers on principle (80%, roll +5)

🎲 **18 +2 = 20** → **High success** (Social, Happiness +1, Best friend +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Very cheerful +2, Outgoing +1, In a slump (2 in a row) -1, Hard option -3, capped at ±5)

> You put on the hat and switch on the fan. It works perfectly. Baroness Prudence Moneybags actually cries and invests her entire yacht in your company.

**Effects:** Stress +5, Money +57, Social +10  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -1, Fitness -1  
**Now:** Happiness 80 (+2) · Health 72 (-1) · Fitness 72 (-1) · Intelligence 60 · Social 65 (+9) · Stress 22 (+5) · Money 639 (+59)

🌱 *The slump is over.*

## Day 407 · Age 70 · The Morning After
`night_out_morning_after` · friends · follow-up · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- **A. Piece the night together (65%, roll +2)  ← chosen**
- B. Apologise to everyone (80%, roll +5)
- C. Stay in bed all day (80%, roll +5)

🎲 **8 +2 = 10** → **Mild success** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> You work most of it out. The cone remains a mystery, but you decide it's yours now. You name it Colin.

**Effects:** Happiness +2, Stress -2  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -2  
**Now:** Happiness 83 (+3) · Health 71 (-1) · Fitness 72 · Intelligence 60 · Social 64 (-1) · Stress 20 (-2) · Money 641 (+2)

🏃 **Activities: A big night out** · 🎲 3 +5 = 8 → Mild failure  
> The queue is long, the club is cold and the DJ only plays songs about tractors. You don't remember much after that, and you wake up worried.

**Effects:** Money -15, Happiness -2 · follow-up `night_out_morning_after` on day 409

## Day 408 · Age 70 · Best in Show
`pet_best_in_show` · pets_and_animals · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

🍀 *Omen: A four-leaf clover (+2 to every roll)*

- A. Train hard for weeks (65%, roll +2, hard)
- B. Fancy costume (80%, roll +5, costs 8)
- **C. Spy on Duchess (80%, roll +5)  ← chosen**
- D. Just enjoy the day (95%, roll +8, easy)
- E. 🎲 Let fate decide

🎲 **7 +5 = 12** → **Mild success** (Intelligence, Stress +1, Best friend +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1, 🍀 A four-leaf clover +2)

> Your spying works and Toast wins, but you were spotted leaving the hedge. Everyone in the café now whispers when you walk in.

**Effects:** Happiness +3, Money +7  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -2, Fitness -1  
**Now:** Happiness 85 (+4) · Health 70 (-1) · Fitness 71 (-1) · Intelligence 60 · Social 63 (-1) · Stress 20 · Money 635 (+9)

🎂 *Birthday! Now 71.*

## Day 409 · Age 71 · The Morning After
`night_out_morning_after` · friends · follow-up · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

🪞 *Omen: A mirror broke this morning (-2 to every roll)*

- A. Piece the night together (55%, roll +0)
- **B. Apologise to everyone (75%, roll +4)  ← chosen**
- C. Stay in bed all day (70%, roll +3)

🎲 **13 +4 = 17** → **High success** (Social +1, Best friend +1, Online cult following +1, Second-hand car +1, Outgoing +1, In high spirits +1, 🪞 A mirror broke this morning -2)

> Your friends laugh it off and send you the funniest photos. All is forgiven, and you have new nicknames.

**Effects:** Social +5, Stress -5  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -3  
**Now:** Happiness 85 · Health 69 (-1) · Fitness 71 · Intelligence 60 · Social 67 (+4) · Stress 15 (-5) · Money 637 (+2)

🏃 **Activities: Study at the library** · 🎲 16 +2 = 18 → High success  
> A long, quiet afternoon of reading. You leave with a head full of facts and a strong desire to share them.

**Effects:** Intelligence +5, Stress -3

## Day 410 · Age 71 · The Goose Remembers
`pet_goose_vendetta` · pets_and_animals · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- **A. Offer a peace loaf (80%, roll +5)  ← chosen**
- B. Challenge it to a duel (65%, roll +2, hard, ☠️ deadly)
- C. Hire a goose lawyer (75%, roll +4, costs 15)
- D. Move to another town (80%, roll +5)

🎲 **20 +5 = 25** → **Extreme success** (Social, Happiness +2, Best friend +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Very cheerful +2, Outgoing +1, In high spirits +1, capped at ±5)

> The goose accepts the loaf, returns your keys polished, and now escorts you to work every morning, hissing at anyone who looks at you funny.

**Effects:** Happiness +10, Stress -10  
**Daily life:** Wages Money +16; Clever at work Money +2; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Intelligence -1, Stress +2  
**Now:** Happiness 94 (+9) · Health 69 · Fitness 71 · Intelligence 64 (-1) · Social 66 (-1) · Stress 4 (-8) · Money 641 (+4)

🏃 **Activities: Train with your membership** · 🎲 5 +2 = 7 → Mild failure  
> You scan your card, change, look at the weights, and somehow end up in the café with a muffin.

**Effects:** Happiness -2 · flags gym_regular

## Day 411 · Age 71 · The Charity Fun Run
`fitness_fun_run` · fitness · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Run the full 10K (65%, roll +2)
- **B. Walk it in fancy dress (80%, roll +5)  ← chosen**
- C. Cheer from the side (80%, roll +5)

🎲 **2 +5 = 7** → **Mild failure** (Social +1, Best friend +1, Online cult following +1, Second-hand car +1, Outgoing +1, In high spirits +1, capped at ±5)

> Your costume blocks your view and you walk into three lamp posts. The children love it. You do not.

**Effects:** Social -3, Happiness -2  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Intelligence -1, Stress +2, Fitness -1  
**Now:** Happiness 89 (-3) · Health 69 · Fitness 70 (-1) · Intelligence 63 (-1) · Social 62 (-4) · Stress 6 (+2) · Money 643 (+2)

## Day 412 · Age 71 · There Are Two of You
`time_paradox_twins` · time_travel · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- **A. Share your life 50/50 (80%, roll +5)  ← chosen**
- B. Ask about the yoghurt (65%, roll +2)
- C. Send future-you back (80%, roll +5)
- D. Start a magic act (80%, roll +5)
- E. 🎲 Let fate decide

🎲 **2 +5 = 7** → **Mild failure** (Social, Stress +2, Best friend +2, Online cult following +1, Second-hand car +1, Outgoing +1, In high spirits +1, capped at ±5)

> You split the week, but you both take Friday off. You spend it arguing over the sofa, then watching telly together awkwardly.

**Effects:** Social -3, Stress +3, Happiness -2 · flags paradox_twins  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3, Intelligence -1, Stress +1  
**Now:** Happiness 87 (-2) · Health 69 · Fitness 70 · Intelligence 62 (-1) · Social 58 (-4) · Stress 10 (+4) · Money 645 (+2)

🌱 *🌧️ In a slump: 2 failures in a row. -1 to every roll until something works.*

## Day 413 · Age 71 · Great-Aunt Mildred's Trifle
`food_cursed_trifle` · food_disasters · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- **A. Follow it exactly (80%, roll +5)  ← chosen**
- B. Skip the chanting (75%, roll +4)
- C. Improve the recipe (60%, roll +1)
- D. Buy one and lie (80%, roll +5, costs 8)

🎲 **7 +5 = 12** → **Mild success** (Happiness, Intelligence +2, Course certificate +1, Gaming PC +1, Fancy kitchen +1, Very cheerful +2, Very easily bored -2, In a slump (2 in a row) -1, In high spirits +1)

> The family love the trifle, but your voice is stuck in the chanting key for a week. You order coffee in plainsong.

**Effects:** Happiness +5, Social +3  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Intelligence -1, Stress +1  
**Now:** Happiness 91 (+4) · Health 69 · Fitness 70 · Intelligence 61 (-1) · Social 60 (+2) · Stress 11 (+1) · Money 647 (+2)

🎂 *Birthday! Now 72.*

🌱 *The slump is over.*

## Day 414 · Age 72 · The Mascot of Defeat
`job_failing_mascot` · weird_jobs · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

💇 *Omen: A great hair day (+1 to every roll)*

- **A. Do an inspirational dance (80%, roll +5)  ← chosen**
- B. Start a fight with their mascot (80%, roll +5)
- C. Secretly coach the team (70%, roll +3)
- D. Hide inside the costume (80%, roll +5)

🎲 **19 +5 = 24** → **High success** (Health, Happiness +2, Gym membership +1, Fancy kitchen +1, Spider powers +2, Very cheerful +2, Couch potato -1, In great shape +1, In high spirits +1, 💇 A great hair day +1, capped at ±5)

> Your dance is so passionate the players are moved to tears. They score their first goal in three years. The crowd carries you around the pitch. The turnip head falls off. Nobody cares.

**Effects:** Happiness +10, Social +7  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -5, Intelligence -1, Stress +1, Fitness -1  
**Now:** Happiness 98 (+7) · Health 68 (-1) · Fitness 69 (-1) · Intelligence 60 (-1) · Social 66 (+6) · Stress 12 (+1) · Money 649 (+2)

## Day 415 · Age 72 · Mutiny on the Golden Years
`travel_pensioner_cruise` · travel_mishaps · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Join the mutiny (80%, roll +5)
- **B. Lead a counter-mutiny (65%, roll +2, hard)  ← chosen**
- C. Negotiate peace (75%, roll +4)
- D. Hide in the sauna (75%, roll +4)
- E. 🎲 Let fate decide

🎲 **3 +2 = 5** → **High failure** (Health, Social +1, Best friend +1, Online cult following +1, Second-hand car +1, Gym membership +1, Spider powers +2, Couch potato -1, Outgoing +1, In high spirits +1, Hard option -3, capped at ±5)

> The pensioners see you coming from a mile away. They have been doing this since before you were born. You are tied up with a very nice scarf.

**Effects:** Stress +5, Health -10, Happiness -5  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -4  
**Now:** Happiness 92 (-6) · Health 60 (-8) · Fitness 69 · Intelligence 60 · Social 65 (-1) · Stress 17 (+5) · Money 651 (+2)

## Day 416 · Age 72 · The Great Spoon Debate
`net_spoon_war` · internet_fame · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Write a 40-page rebuttal (65%, roll +2)
- B. Challenge them to a soup-off (65%, roll +2, hard)
- **C. Switch to chopsticks (75%, roll +4)  ← chosen**
- D. Log off and go outside (75%, roll +4)

🎲 **1 +4 = 5** → **Extreme failure** (Intelligence, Health +1, Course certificate +1, Gaming PC +1, Gym membership +1, Spider powers +2, Very easily bored -2, Couch potato -1, In high spirits +1)

> You poke yourself in the eye with a chopstick and fall face-first into the bowl. The clip is titled 'Peasant Drowns in Minestrone'. Your reputation doesn't survive.

**Effects:** Social -7, Happiness -7  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -3  
**Now:** Happiness 85 (-7) · Health 62 (+2) · Fitness 69 · Intelligence 60 · Social 57 (-8) · Stress 17 · Money 653 (+2)

🌱 *🌧️ In a slump: 2 failures in a row. -1 to every roll until something works.*

## Day 417 · Age 72 · The Great Cheese Chase
`sport_cheese_chase` · sports_and_competitions · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

🌈 *Omen: A double rainbow (+1 to every roll)*

- A. Sprint after the cheese (60%, roll +1, hard, ☠️ deadly)
- B. Roll down like a log (80%, roll +5)
- **C. Bring a snowboard (75%, roll +4)  ← chosen**
- D. Run the cheese betting stall (90%, roll +7, easy)

🎲 **16 +4 = 20** → **High success** (Intelligence, Health +1, Course certificate +1, Gaming PC +1, Gym membership +1, Spider powers +2, Very easily bored -2, Couch potato -1, In a slump (2 in a row) -1, In high spirits +1, 🌈 A double rainbow +1)

> You carve down the hill in style, grab the cheese mid-air and land a perfect trick. The village changes the rules the next morning.

**Effects:** Social +10, Happiness +7  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -4, Fitness -1  
**Now:** Happiness 91 (+6) · Health 64 (+2) · Fitness 68 (-1) · Intelligence 60 · Social 66 (+9) · Stress 17 · Money 655 (+2)

🌱 *The slump is over.*

🏃 **Activities: Go for a run** · 🎲 4 +4 = 8 → Mild failure  
> You get a stitch after four minutes and spend the rest of the run pretending to look at birds.

**Effects:** Happiness -2

## Day 418 · Age 72 · Professional Mattress Tester
`job_mattress_tester` · weird_jobs · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Sleep with total commitment (80%, roll +5)
- B. Write brutally honest reviews (65%, roll +2)
- C. Bounce on every bed (80%, roll +5)
- **D. Unionise the display beds (80%, roll +5)  ← chosen**
- E. 🎲 Let fate decide

🎲 **8 +5 = 13** → **Mild success** (Social +1, Best friend +1, Online cult following +1, Second-hand car +1, Outgoing +1, In high spirits +1, capped at ±5)

> You win longer naps, but the agreement also says everyone must wear matching nightcaps. Itchy, but it's a start.

**Effects:** Social +3, Stress -2, Money +4  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -5; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -4  
**Now:** Happiness 88 (-1) · Health 66 (+2) · Fitness 68 · Intelligence 60 · Social 68 (+2) · Stress 15 (-2) · Money 661 (+6)

🎂 *Birthday! Now 73.*

## Day 419 · Age 73 · Too Rich to Function
`money_buy_volcano` · money_madness · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Buy the volcano (60%, roll +1, hard, costs 200, ☠️ deadly)
- B. Solid-gold hamster wheel (80%, roll +5, costs 120)
- **C. The face-shaped island (80%, roll +5, costs 250)  ← chosen**
- D. Give it all to a pigeon charity (80%, roll +5, costs 100)
- E. 🎲 Let fate decide

🎲 **14 +5 = 19** → **High success** (Money, Social +2, Best friend +1, Online cult following +1, Second-hand car +1, Thrifty +1, Outgoing +1, In high spirits +1, capped at ±5)

> Sailors use your island's nose as a landmark. Tourists pay to picnic on your eyebrows. Somehow, it turns a profit.

**Effects:** Money -250, Happiness +10, Social +7  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -3; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -1  
**Now:** Happiness 96 (+8) · Health 66 · Fitness 68 · Intelligence 60 · Social 73 (+5) · Stress 15 · Money 415 (-246)

## Day 420 · Age 73 · Famous Overnight
`net_overnight_celebrity` · internet_fame · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Go live and lean into it (80%, roll +5)
- B. Delete every app (75%, roll +4)
- C. Sell merch immediately (65%, roll +2)
- **D. Post a humble explanation (80%, roll +5)  ← chosen**

🎲 **12 +5 = 17** → **High success** (Social, Stress +2, Best friend +2, Online cult following +1, Second-hand car +1, Outgoing +1, In high spirits +1, capped at ±5)

> People find it charming. The fuss dies down and you come out of it with some fans and less panic.

**Effects:** Social +5, Stress -5  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -3; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -5, Social -2, Stress +1, Fitness -1  
**Now:** Happiness 94 (-2) · Health 66 · Fitness 67 (-1) · Intelligence 60 · Social 75 (+2) · Stress 11 (-4) · Money 419 (+4)

🏃 **Activities: A big night out** · 🎲 4 +5 = 9 → Mild failure  
> The queue is long, the club is cold and the DJ only plays songs about tractors. You don't remember much after that, and you wake up worried.

**Effects:** Money -15, Happiness -2 · follow-up `night_out_morning_after` on day 422

## Day 421 · Age 73 · The Suspicious Inheritance
`family_suspicious_inheritance` · family_chaos · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Accept everything (80%, roll +5)
- B. Ask for a death certificate (60%, roll +1)
- **C. Play the cursed accordion (65%, roll +2, hard)  ← chosen**
- D. Just make him a cup of tea (80%, roll +5)

🎲 **3 +2 = 5** → **High failure** (Happiness, Social +2, Best friend +1, Online cult following +1, Second-hand car +1, Fancy kitchen +1, Very cheerful +2, Outgoing +1, Bickering -1, In high spirits +1, Hard option -3, capped at ±5)

> The curse turns out to be 'every seagull within 10 miles answers the call'. They all come. They stay for the weekend.

**Effects:** Happiness -11, Social -7, Stress +5  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -3; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -2  
**Now:** Happiness 82 (-10) · Health 66 · Fitness 67 · Intelligence 60 · Social 67 (-8) · Stress 16 (+5) · Money 408 (+4)

## Day 422 · Age 73 · The Morning After
`night_out_morning_after` · friends · follow-up · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Piece the night together (65%, roll +2)
- **B. Apologise to everyone (80%, roll +5)  ← chosen**
- C. Stay in bed all day (75%, roll +4)

🎲 **4 +5 = 9** → **Mild failure** (Social +1, Best friend +1, Online cult following +1, Second-hand car +1, Outgoing +1, In high spirits +1, capped at ±5)

> You apologise to the group chat and accidentally to your gran. She has questions.

**Effects:** Social -2  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -3; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -2  
**Now:** Happiness 83 (+1) · Health 66 · Fitness 67 · Intelligence 60 · Social 64 (-3) · Stress 16 · Money 412 (+4)

🌱 *🌧️ In a slump: 2 failures in a row. -1 to every roll until something works.*

## Day 423 · Age 73 · The Lottery Ticket
`money_lottery_ticket` · money_madness · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- **A. Buy a lottery ticket (80%, roll +5, costs 8)  ← chosen**
- B. Buy a scratchcard instead (80%, roll +5, costs 8)
- C. Hand the found ticket to the stranger (80%, roll +5)
- D. Walk past and keep your money (70%, roll +3)
- E. 🎲 Let fate decide

🎲 **11 +5 = 16** → **High success** (Happiness +2, Fancy kitchen +1, Very cheerful +2, In a slump (2 in a row) -1, In high spirits +1)

> Four numbers come up! It's not the jackpot, but it's a tidy win, and you spend the evening practising your rich-person laugh.

**Effects:** Money -8, Happiness +5  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -3; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3, Fitness -1  
**Now:** Happiness 88 (+5) · Health 66 · Fitness 66 (-1) · Intelligence 60 · Social 63 (-1) · Stress 16 · Money 408 (-4)

🎂 *Birthday! Now 74.*

🌱 *The slump is over.*

## Day 424 · Age 74 · The Wardrobe With Opinions
`ghost_possessed_wardrobe` · supernatural · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

🪐 *Omen: Mercury is in retrograde (-1 to every roll)*

- A. Let the ghost pick your outfit (80%, roll +5)
- B. Go out in your pyjamas (80%, roll +5)
- **C. Argue with the wardrobe (60%, roll +1)  ← chosen**
- D. Buy a new, unhaunted wardrobe (65%, roll +2, costs 38)

🎲 **5 +1 = 6** → **Mild failure** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1, 🪐 Mercury is in retrograde -1)

> The argument ends in a draw. The wardrobe releases exactly one shoe. You go out in one shoe and one slipper.

**Effects:** Intelligence -3, Happiness -2, Stress +2  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -3; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -3  
**Now:** Happiness 86 (-2) · Health 65 (-1) · Fitness 66 · Intelligence 57 (-3) · Social 62 (-1) · Stress 18 (+2) · Money 412 (+4)

## Day 425 · Age 74 · The Perpetual Motion Machine
`invent_perpetual_motion` · inventions · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Switch it on properly (45%, roll -2, hard)
- **B. Patent it first (60%, roll +1, costs 15)  ← chosen**
- C. Show it to Casey (80%, roll +5)
- D. Smash it with a hammer (75%, roll +4)

🎲 **16 +1 = 17** → **High success** (Course certificate +1, Gaming PC +1, Very easily bored -2, In high spirits +1)

> The patent goes through. Engineers ring you for advice and you feel very important and quite clever.

**Effects:** Money -15, Intelligence +5, Social +5  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -3; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -3, Intelligence -1  
**Now:** Happiness 86 · Health 64 (-1) · Fitness 66 · Intelligence 61 (+4) · Social 66 (+4) · Stress 18 · Money 401 (-11)

## Day 426 · Age 74 · The Great Reunion Cook-Off
`family_reunion_cookoff` · family_chaos · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Cook your signature dish (65%, roll +2)
- B. Sabotage the competition (80%, roll +5)
- **C. Volunteer as judge (80%, roll +5)  ← chosen**
- D. Order a takeaway (75%, roll +4, costs 15)

🎲 **1 +5 = 6** → **Extreme failure** (Health, Social +1, Best friend +1, Online cult following +1, Second-hand car +1, Gym membership +1, Spider powers +2, Couch potato -1, Outgoing +1, Bickering -1, In high spirits +1, capped at ±5)

> You eat so much you fall asleep mid-judging and are carried home like a sack. When you wake up, both sides of the family have declared you their enemy.

**Effects:** Social -10, Happiness -7, Health -3  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -3; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +2; Everyday life Happiness -1, Intelligence -1, Fitness -1  
**Now:** Happiness 81 (-5) · Health 63 (-1) · Fitness 65 (-1) · Intelligence 60 (-1) · Social 55 (-11) · Stress 18 · Money 405 (+4)

## Day 427 · Age 74 · The Charity Fun Run
`fitness_fun_run` · fitness · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

🥠 *Omen: An ominous fortune cookie (-1 to every roll)*

- A. Run the full 10K (60%, roll +1)
- **B. Walk it in fancy dress (75%, roll +4)  ← chosen**
- C. Cheer from the side (80%, roll +5)

🎲 **3 +4 = 7** → **Mild failure** (Best friend +1, Online cult following +1, Second-hand car +1, Outgoing +1, In high spirits +1, 🥠 An ominous fortune cookie -1)

> Your costume blocks your view and you walk into three lamp posts. The children love it. You do not.

**Effects:** Social -3, Happiness -2  
**Daily life:** Wages Money +16; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -3; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Rest and recovery Health +1; Everyday life Happiness -1  
**Now:** Happiness 81 · Health 64 (+1) · Fitness 65 · Intelligence 60 · Social 51 (-4) · Stress 18 · Money 409 (+4)

🌱 *🌧️ In a slump: 2 failures in a row. -1 to every roll until something works.*

## Day 428 · Age 74 · The Cursed Car Boot Bargain
`super_car_boot_curse` · supernatural · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Sell it at the next car boot (80%, roll +5)
- B. Hire an exorcist (75%, roll +4, costs 22)
- C. Befriend the clown (80%, roll +5)
- **D. Read the small print (60%, roll +1)  ← chosen**
- E. 🎲 Let fate decide

🎲 **16 +1 = 17** → **High success** (Intelligence +1, Course certificate +1, Gaming PC +1, Very easily bored -2, In a slump (2 in a row) -1, In high spirits +1)

> The label reads "Curse void if owner says please". You say please. The clown politely evaporates, leaving behind a voucher for a free cream tea.

**Effects:** Intelligence +7, Stress -7, Happiness +5  
**Daily life:** Wages Money +16; Clever at work Money +3; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -3; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -3, Intelligence -1, Stress +1  
**Now:** Happiness 86 (+5) · Health 64 · Fitness 65 · Intelligence 66 (+6) · Social 50 (-1) · Stress 12 (-6) · Money 416 (+7)

🎂 *Birthday! Now 75.*

🌱 *The slump is over.*

🏆 **Friends Forever**: Still have your best friend at 75

🏃 **Activities: Go for a run** · 🎲 19 +4 = 23 → High success  
> A lovely run. Your lungs burn, the park is beautiful and you get home feeling brand new.

**Effects:** Fitness +5, Happiness +5

## Day 429 · Age 75 · You Are Not Kaz Moonbeam
`celeb_mistaken_pop_star` · celebrity_encounters · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Perform the show (80%, roll +5)
- B. Mime and let backup do it (95%, roll +8, easy)
- **C. Tell the truth (80%, roll +5)  ← chosen**
- ~~Swap places with the real Kaz~~ (locked: social 50 < 55)

🎲 **2 +5 = 7** → **Mild failure** (Intelligence, Social +1, Best friend +1, Course certificate +1, Online cult following +1, Second-hand car +1, Gaming PC +1, Very easily bored -2, Outgoing +1, In high spirits +1, capped at ±5)

> They believe you, eventually, then drop you at the wrong supermarket on the other side of town.

**Effects:** Happiness -3, Social -2  
**Daily life:** Wages Money +16; Clever at work Money +3; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -3; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Getting older Health -1; Everyday life Happiness -3, Intelligence -1, Stress +1, Fitness -1  
**Now:** Happiness 88 (-3) · Health 63 (-1) · Fitness 69 (-1) · Intelligence 65 (-1) · Social 47 (-3) · Stress 13 (+1) · Money 423 (+7)

🏃 **Activities: Study at the library** · 🎲 18 +2 = 20 → High success  
> A long, quiet afternoon of reading. You leave with a head full of facts and a strong desire to share them.

**Effects:** Intelligence +5, Stress -3

## Day 430 · Age 75 · Too Rich to Function
`money_buy_volcano` · money_madness · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)

- A. Buy the volcano (60%, roll +1, hard, costs 200, ☠️ deadly)
- B. Solid-gold hamster wheel (80%, roll +5, costs 120)
- C. The face-shaped island (80%, roll +5, costs 250)
- **D. Give it all to a pigeon charity (80%, roll +5, costs 100)  ← chosen**

🎲 **11 +5 = 16** → **High success** (Social, Stress +1, Best friend +2, Online cult following +1, Second-hand car +1, Outgoing +1, In high spirits +1, capped at ±5)

> The pigeons build you a statue out of breadcrumbs. You feel warm, fuzzy and oddly respected by birds everywhere.

**Effects:** Money -100, Happiness +7, Stress -10, Social +7  
**Daily life:** Wages Money +16; Clever at work Money +3; Driven at work Money +3; Rent and bills Money -5; Treats and lifestyle Money -2; Work Stress +1; Married life Happiness +1; The grown-up kids visit Happiness +1; Relationship: bickering Stress +1; Pets Money -2, Stress -1; Second-hand car Money -2; Gaming PC Social -1; Gym membership Money -1; Garden hot tub Money -1, Stress -1; Season ticket Money -1, Happiness +1; Everyday life Happiness -4, Intelligence -1, Stress +3  
**Now:** Happiness 94 (+6) · Health 0 (-63) · Fitness 69 · Intelligence 69 (-1) · Social 53 (+6) · Stress 3 (-7) · Money 331 (-92)

# 🪦 Died peacefully of old age
Died at age 75 on day 430. **Life score 671.** Passes on: Family photo album and 82 money.
Epitaph choices: *“4 kids. Zero regrets. Some regrets.”* / *“Smiled through all of it.”* / *“They tried their best. You didn't always help.”*

---

## Summary

- **Ended:** Died peacefully of old age (age 75, day 430)
- **Days logged:** 430
- **Achievements:** Zen Master, With Great Power, Living the Dream, Seen It All, Corner Office, Hopeless Romantic, Money Bags, Full House, Friends Forever
- **Final:** Happiness 94 · Health 0 · Fitness 69 · Intelligence 69 · Social 53 · Stress 3 · Money 331 · Sharing a flat, income 16/day, rent 5/day, Married (Marley), 4 children (Jesse, Billie, Max, Ari), 2 pets (Toast, Captain Whiskers)
- **Outcomes:** High success 181, Mild success 110, Mild failure 74, High failure 27, Extreme success 20, Extreme failure 18

## Life in numbers

**Days:** 430 (Teen 28, Young adult 70, Adult 280, Senior 52)

| Stat | Average | Lowest | Highest |
|---|---|---|---|
| Happiness | 85 | 46 | 98 |
| Health | 94 | 0 | 100 |
| Fitness | 53 | 42 | 75 |
| Intelligence | 63 | 50 | 83 |
| Social | 59 | 26 | 84 |
| Stress | 25 | 1 | 57 |
| Money | 763 | 2 | 2652 |

**Money:** 0 days in debt (0%). Where it went: Wages +7897, Driven at work +1062, Events +905, Clever at work +566, Dating -70, Pets -247, Gym membership -314, Garden hot tub -326, Season ticket -408, Raising the kids -418, Second-hand car -724, Rent and bills -1965, Treats and lifestyle -4813  
**Daily life (days it happened):** Gaming PC 419, Everyday life 412, Season ticket 408, Rent and bills 393, Wages 374, Driven at work 374, Work 374, Second-hand car 362, Treats and lifestyle 353, Garden hot tub 326, Gym membership 314, Married life 237, Clever at work 139, Pets 132, The grown-up kids visit 122, Raising the kids 112, Relationship: bickering 97, Dating 70, Getting older 67, Rest and recovery 63, Lonely 1, Friends cheer you up 1  
**Outcomes:** High success 181 (42%), Mild success 110 (26%), Mild failure 74 (17%), High failure 27 (6%), Extreme success 20 (5%), Extreme failure 18 (4%). Natural 20s: 20, natural 1s: 18.  
**Options picked:** easy 22 (worked 86%), hard 30 (worked 40%), normal 378 (worked 74%). Deadly options picked: 0. Fate decided: 0.  
**Omens:** 92 days (A black cat crossed the path 13, A four-leaf clover 10, A mirror broke this morning 10). **Tokens:** 0 earned, 0 lucky rerolls (0 turned a failure around).  
**Events:** 89 different, follow-ups 17. Most common categories: family_chaos 50, food_disasters 38, weird_jobs 31, internet_fame 27, seasonal 26  
**Flags gained:** course_certificate ×5, shaped_by_behind_the_wheel, shaped_by_job_mattress_tester, spider_bitten, cult_following, spider_powers, shaped_by_sport_mistaken_athlete, shaped_by_sport_cheese_chase, best_friend, shaped_by_work_promotion, shaped_by_net_viral_sneeze, time_traveller, paradox_twins  
