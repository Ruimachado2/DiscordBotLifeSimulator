# CLAUDE.md

A Discord bot that runs a group "game of life". Each day the channel votes
on an event card, a D20 roll decides the outcome, and the character's stats,
relationships and form change. When the character dies, a new life starts.
Python 3, discord.py, APScheduler, SQLite.

## Keeping this file current (do this every session)

This file is the memory between sessions. **Before you end a task that
changed the project, update CLAUDE.md** if any of these changed:

- the layout: a new package, module, folder or entry point
- a new system or mechanic (add a line under "Systems", or update one)
- a card field, condition field, flag or convention that card authors need
- how to run, test or check something
- a decision or constraint a later session would otherwise get wrong

Keep it short. Add a line or fix a line in place, and remove anything that
is no longer true. Detailed docs belong in the package `__init__.py` maps
and `events/__init__.py`; this file points at them and doesn't copy them.
Don't add a changelog: git history does that. If nothing above changed,
leave the file alone. Mention the CLAUDE.md change in your summary.

## Keeping the player guide current (do this every update)

`docs/game_tutorial.md` explains every rule to **players**, not coders. Any
change players can notice must update it in the same commit: a new or
changed mechanic, balance number, stat, form, trait or item, shop or
activity choice, achievement, omen, season, command, or event category.
Write for players: plain British English, no code names, flags or file
paths, real numbers ("−2 on every roll", not `DEPRESSED_ROLL_PENALTY`).
Fix the existing section in place; add a section (and a contents line)
only for a new system. Mention the guide change in your summary.

## Layout

Every package's `__init__.py` starts with a map of its files. Read the map
before going into a package. Keep the maps current too when you add or
rename a file.

| Path | What it is |
|---|---|
| `main.py` | Starts the bot. The token is `DISCORD_TOKEN` in `.env` |
| `docs/game_tutorial.md` | The player guide: every rule explained for players. Update it with every player-facing change |
| `docs/emoji_list.md` | Every emoji in the game, where it's used, repeats and alternatives not picked. Written by `python -m playtester.emoji_list`, never by hand; a test fails when it's out of date |
| `writer_tools/` | Command-line tools for story writers: `new_story`, `check_story` (plain-language errors, "did you mean", warnings for dead cards and flags nobody sets), `story_map` (Mermaid diagram + branch table), `flags` (search), `story_links` (writes the generated "Story links" comment atop each Python card: what it follows, always books and may book; rerun it after changing `followup`, `failure_followup` or `after`, a test fails when stale), `flags_doc` (writes the `docs/flags/` folder, generated: rerun it after adding flags, never edit it by hand). Run as `python -m writer_tools.<tool>`; the map in its `__init__.py` lists them |
| `stories/` | YAML story files written by non-coders (cards in plain text, loaded with the Python cards). `_example_story.yaml` is the template. Guide: `docs/story_writing_guide.md` |
| `docs/flags/` | Every flag, one file per concept (a category's flags, moods, mutations, injuries, items...), with what it is and which cards give, take away, need or refuse it. `README.md` is the index. Written by `python -m writer_tools.flags_doc`, never by hand; not enforced by a test, so rerun it when you add flags. A new story gets its own file |
| `docs/` | Every doc but this file and the README: the player guide, admin guide, emoji list, flags list, lore and the writers' guide |
| `docs/lore.md` | The story behind the world (geese, the llama cult, Grizelda...) for players. Deliberately vague |
| `docs/lore_for_card_writers.md` | How to write each part of the world so cards stay consistent. **Read it before writing any card**; a new recurring oddity gets an entry here and in `docs/lore.md` |
| `docs/admin_guide.md` | The server admin guide: invite, permissions, the game channel, admin commands. Update it when admin commands, the bot's Discord permissions or intents, or poll times change |
| `engine/` | The game rules, with no Discord code. Used as one module (`engine.play_day()`, `engine.STATS`): every public name is re-exported in `engine/__init__.py` |
| `engine/data/` | Numbers and lists to tune: `constants.py` (stats, sizes, stages, difficulty), achievements, forms, traits, personality, omens, crazy days, seasons, names, epitaphs, `emojis.py` (every emoji the code prints) |
| `events/` | Event cards: one file per event, one folder per category (plus YAML stories from `stories/`, loaded by `story_files.py`). **`events/__init__.py` is the full card format reference** |
| `game/` | The Discord side: poll cycle, embeds, buttons, menu votes (shop, activities), epitaph vote, weekly recap; `game/commands/` holds the slash commands |
| `database/` | SQLite, one file per table area. Used as one module (`database.get_character()`); `database.use()` switches the file. One file holds many games: every call is for the current game (see Systems). Each thread reuses one open connection: always query through `with database.connect() as db:`, never `sqlite3.connect()` or `.close()` it. Reads asked many times a day are marked `@remembered` (`connection.py`), which keeps the answer until something is saved: only ever on a function that just reads |
| `playtest.py` + `playtester/` | The offline terminal tester. It uses the same engine as the bot. `--play` in a real terminal of 60×20 or more is a split screen (`screen.py`; `--no-split` or piped output scrolls instead): the game still just prints, and `Screen` collects it into pages shown when it waits for the player, so new output needs no screen code. The character box is `dashboard.py`. Print player text with `say()`/`wrap()` (`output.py`) so it folds to the window |
| `exe_launcher.py` + `build_exe/` | The Windows exe of the offline game for friends without Python: `powershell -File build_exe/build.ps1` writes `dist/LifeSimulator.exe` (plays `--play` by default; saves in `data/` beside the exe). New card folders load on their own; a new data file read from disk needs adding to `datas` in `build_exe/LifeSimulator.spec`. When frozen, `PROJECT_ROOT` in `playtester/` is the exe's folder |
| `tests/` | Unit tests (pytest) of the engine's rules, one `test_<system>.py` each; fixtures in `conftest.py` |
| `logs/` | Markdown logs written by the playtester (git-ignored for now; the few older logs already committed stay tracked) |
| `data/` | Runtime databases and pictures (git-ignored; only the **root** `data/` is ignored, not `engine/data/`) |

## Systems (where to look)

- A day: `engine/day.py` `play_day()` runs everything below in order
- Games: one per Discord server (game id = guild id), all in one database. Every table but `voters` has a `game_id`, and every query must filter on it. The game is chosen once per entry point, never passed around: `GameTree` and `GameView` in `game/games.py` choose it for commands and buttons, `for_every_game()` in `game/client.py` for scheduled jobs, and the playtester uses game 1. Code outside `with database.game(id):` fails loudly. `engine/` never knows about games
- Drawing the event: `event_draw.py` (weights, seasons, follow-ups, item traits, personality). Fewer repeats: `repeat_factor()` makes events seen in the last `REPEAT_WINDOW_DAYS` (and categories seen in the last `CATEGORY_RECENT_DAYS`) rarer, read from `database.get_recent_days()`. Everything that depends on the category or the character is worked out once per draw (`draw_state()`), because there are over 3,300 cards
- Options and conditions: `options.py`; card validation: `cards.py`
- Something on their mind: after a big day, maybe a `mind_` card next day (`events/thoughts/`). Dwelling sets `think_` (penalty trait), which becomes a `quirk_` trait after `THOUGHT_DAYS` (`engine/thoughts.py`, `engine/data/thoughts.py`, `thoughts` table)
- Life story: at death `report["life_story"]` (`engine/biography.py`) is posted after the death card. Plain prose from the history, never a town story's answer
- Storytellers: `choose_event()` draws `events/storyteller/` on day 1; the `teller_` flag (a trait) multiplies meltdown, ambush, mishap and disaster-spread chances (`engine/storyteller.py`, `engine/data/storytellers.py`)
- Voices: about 40% of polls a strong stat or personality side butts in (`engine/voices.py`, lines in `engine/data/voices.py`). Each voice is always the same sort (reads truly, blusters or chatters) and never ranks a town story's `answer` options
- Shut doors: a poll shows one option the character can't take and what it needs (`engine/doors.py`). Only plain needs are shown; a secret flag hides the whole option
- Dice, outcome levels (thresholds `TOTAL_TO_GET_*` in `constants.py`: 2–6 high failure, 7–10 mild failure, 11–14 mild success, 15–19 high success), votes: `rolls.py`; modifiers and odds: `modifiers.py`
- Effects, sets, flags, traits: `effects.py`
- Daily costs, drift, health, ageing, death: `daily.py`; stages and forms: `stages.py`
- Personality: `personality.py` (rolled per life); growth and momentum: `growth.py`
- Partner personality and compatibility: `partner.py`
- More than one partner: `lovers` counts partners beside the main one (`{"lovers": "+1"}`, `{lover}` in text). Kept from a dating/married partner it's an affair (daily stress) unless the `open_relationship` flag is set (dropped when the partner leaves). Every extra partner gives an uncapped −`JUGGLING_PENALTY_PER_LOVER` on romance categories and on options that add a partner, so big harems need natural 20s. Cards in `events/affairs/`; achievements Spinning Plates (3), The Harem (5), Took It to the Grave. `partner_forgave` and `open_relationship` belong to one partner: `sync_partner()` drops them (`PARTNER_FLAGS`) when the character is single. Rules in `partner.py`, numbers in `constants.py`
- Channel moments: `engine/moments.py`. High stakes: the first poll posted on `HIGH_STAKES_WEEKDAY` (Saturday) has every stat change ×`HIGH_STAKES_MULTIPLIER` (`play_day(stakes=...)`; `game/cycle.py` `mark_high_stakes()` picks the poll, saved in the `high_stakes` table). `/predict` saves guesses in `predictions` (cleared at poll close); `settle_predictions()` pays interactions or a token. A deadly death posts who voted for it (`blamed_voters()`). Playtester `stakes`
- Showing consequences: `engine/consequences.py`. The `causes` table keeps which choice gave each flag, opinion, standing and booked event; `event_cause()` turns it into the poll's "This links to your past" line (`report["because"]`), and each day that followed from the past is a row in `links`. `deciding_modifier()` (`rolls.py`) names what tipped the roll, `turning_points()` is the story in `/story` and on the death card. Events that follow from a choice are also likelier to be drawn (`follows_from_past()` in `event_draw.py`, `CONSEQUENCE_*`), and guaranteed after `QUIET_DAYS_TO_GUARANTEE_CONSEQUENCE` days without one: about 25% of days follow from a choice (it was 13%; the balance report has the share). The poll shows, under each option, what sways the roll (`main_reasons()`) and which earlier choice opened it (`option_stakes()`). **Nothing ever says what a choice may lead to** (no "could come back later" or "will be remembered"): it swayed the vote. Reactions and `mind_` cards get their cause after the day (`record_aftermath_causes()`). All worked out from the cards' own conditions and follow-ups: a card author does nothing extra. Words and scores in `engine/data/consequences.py`. Flags everyone has (`ORDINARY_FLAGS`) don't count as a cause
- Life ambitions: the goal the channel votes on at 18, 40 and 65 (`engine/ambitions.py`, steps and rewards in `engine/data/ambitions.py`, `ambition_steps` table). It's an `ambition_<id>` trait (`traits.py`: the categories it makes likelier); one step a night is ticked when a card condition holds, two steps book its crossroads card, all four set `fulfilled_<id>`. Cards in `events/ambitions/`; files starting with `_` there are shared options, not cards. In the balance report (careful votes) about half of lives fulfil theirs
- Choices that count whatever the roll: an option's `choice_sets` (same format as `sets`) always happens, on top of `sets`/`failure_sets`. All six texts must agree with it
- Known for: options marked `"conduct"` (`honest`, `shifty`, `kind`, `selfish`; about 430 of them) move two scales whatever the roll (`engine/conduct.py`, numbers in `engine/data/conduct.py`, `conduct` table). Four more of one kind than its opposite earn a `known_` trait: +1 on options of that kind, −1 on the opposite. Cards in `events/conduct/`. Mark a new option when it's plainly one of the four, never one made because of depression. Fate's picks don't count
- The four doors (`events/paths/`): at `AGE_TO_CHOOSE_PATH` `play_day()` books `path_fork`; one `path_` flag a life (a trait), each a three-card `after` chain ending in `path_<id>_top` (achievement). The heist, election and song contest refuse one path each
- Payoffs: a `known_` or `fulfilled_` flag opens things: `events/ambitions/fulfilled_*.py` (once a life) and options on ordinary cards with that flag condition. A new ambition or name should get some
- Echoes: a card with `"echo": "triumph"` or `"disaster"` brings up a real past day by name (`{past_event}`, `{past_choice}`), picked by `echoed_day()` in `engine/echoes.py`; only categories in `ECHO_CATEGORIES` (`engine/data/echoes.py`), so a new public, everyday category should be added there. Cards in `events/echoes/`; the text must fit any day
- Learning: picking an option picked before in the life gives +2 if it failed last time, +1 if it worked (`practice_modifiers()` in `modifiers.py`, read from the history)
- Weekly recap: `engine/recap.py` (data) and `game/recap.py` (post)
- Seasons, omens and crazy days: `dates.py`. Change the date with `engine.dates.TODAY`, never a copy of it. `FLAG_DATE_OMENS` replace a date's omen for a character with a flag (the witch's +8 Friday the 13th, also added to menu rolls). An event can earn the next poll an omen: add an entry to `EARNED_OMENS` in `engine/data/omens.py` (a "happened" entry plus an omen id; read from the history, so no flag), e.g. a natural 20 on the happy poem in `storm_poetry.py` gives the double rainbow
- Poll times: `game/schedule.py` (`PACE_HOURS`: 1, 2 or 3 a day, default 2; crazy days add a poll every 2 hours, 09:00–01:00). The scheduler wakes every hour: an open poll closes at its saved `ends_at`, otherwise a poll is posted on a change-over hour, so `/pace` can change at any time without rescheduling. Crazy dates and their chance are in `engine/data/crazy_days.py`
- Achievements, score, epitaphs, new lives: `lives.py`; voter credit: `voters.py`. `/achievements` shows locked ones closest first: `PROGRESS` (now, goal) and `HINTS` in `engine/data/achievements.py`, read by `achievement_progress()`. A new countable or hidden achievement should get one
- The death collection: every cause of death found across the game's lives (`engine/deaths.py`, read from the `lives` table, `/deaths`). Every card `deadly` text and the daily-life causes (`DEATH_*` in `constants.py`, forms' `worn_out`) count; a new `deadly` text is a new way to die
- The possessed voter: as a poll with `VOTERS_TO_ALLOW_POSSESSION`+ voters closes, `POSSESSION_CHANCE` that one vote is secretly moved to the opposite option (`engine/possession.py`, done in `game/cycle.py` `finish_day()`, revealed in the results). Voter credit uses the real votes; disliked players (see personal tokens) are likelier to be picked. Playtester: `vote 2 1 3`
- Personal tokens: each player's own, per life (columns on `voter_stats`, cleared with it). Every poll vote, menu vote or menu opened is an interaction; every `INTERACTIONS_TO_GET_TOKEN` earns one (max `PERSONAL_TOKENS_MAX`). `/token` spends them, one action a day, always announced. Favour (−5 to 5) is how the character feels about a player: kind actions raise it, mean ones lower it; disliked players' votes count half (`engine.pick_poll_winner()`), favoured ones win ties. Spells (`/token bless`, `/token curse`) are traits for a few days, logged in `token_actions`; a natural 20 breaks curses and backfires on the caster. `/token loud` makes a vote count double for the day (blamed, −1 favour, if it wins and fails); `settle_loud_voices()` runs at poll close. `/token sponsor` gives an option +1 if it wins (`play_day()` adds it; ±1 favour on how it turns out). `/token name` picks the next partner's, baby's or pet's name; `sync_names()` claims it (+1 favour). `/token exorcise` keeps that player from being possessed today and lifts the newest curse (+1 favour if it did). `/token donate` turns 3 personal tokens into 1 community token (+2 favour). `/token hex` targets another voter (`engine/hexes.py`): possess, mute or swap land at poll close (`apply_hexes()`, before the random possession; credit still uses the honest votes), steal rolls a D20 at once. One hex per target a day; the target gets a free revenge hex for `REVENGE_DAYS`; exorcised players can't be possessed. Community tokens stay separate and are only spent by vote. Rules in `engine/tokens.py`, numbers and spells in `engine/data/tokens.py`; playtester `bless`, `curse`, `token`
- Menus (votes players start themselves; no day passes): `engine/menus.py` (choices, majority vote, doing it) and `game/menus.py` (the vote, run alongside the day's poll for `MENU_MINUTES`). `/shop` buys items (`item_` traits) and memberships (`club_` traits, used by `events/activities/clubs.py`); `/home` moves house (cards with `"home": True`, `events/homes/moving.py`). The shop and homes show everything: what only lacks money becomes a "Save for" choice (the `savings` table; buying it gives `SAVINGS_GOAL_JOY`), at most `MAX_MENU_CHOICES` buttons. Parents lose patience with a grown-up at home (`engine/home.py`, numbers in `engine/data/home.py`): hints, board, house rules, then a shared flat; `home_owner` pays a mortgage instead of rent. `/activity` picks the gym, a job hunt, a course or a night out. Anyone can start one; `/shoplimit`, `/homelimit` and `/activitylimit` set uses a day (0–3, default 1, per local date). Their cards have `"shop": True` (`events/shopping/`) or `"activity": True` (`events/activities/`); activities lead to events through flags (`gym_regular` → `events/fitness/`) and follow-ups (course → `course_exam`). Playtester: `shop`, `home` and `do`, no limit; the autopilot uses them on 10% and 30% of days
- Epic chains: multi-poll stories told with `followup_only` cards (or `after` cards, see Story chains) booked a day apart, once a life: `events/heist/`, `events/election/`, `events/haunted_manor/`. Early successes set flags that later options need; the finale sets the flag an achievement checks (`heist_pulled_off`, `elected_councillor`, `manor_settled`). Copy one of these for a new chain
- The street war: a natural 1 on "Give Earth a glowing review" in `alien_customer_survey` books `war_arrival` (`after`), the start of a 14-card saga in `events/street_war/` (all `followup_only`, wired with `followup`/`failure_followup`). `war_first_strike` picks a side flag (`war_side_street`, `war_side_aliens`, `war_diplomat` or none), a failure in `war_leak` sets `war_culprit`, and the rescue and bin-lid charge set `war_hero`; later options and endings check them. The four endings (`war_peace_party`, `war_street_wins`, `war_aliens_win`, `war_standoff`) set one outcome flag (`war_peace` earns Galactic Diplomat) and clear the saga's working flags in both `sets` and `failure_sets`; a new ending must do the same (`tests/test_street_war.py` checks it). Neighbour standing moves through explicit `rep` sets: the folder isn't a faction category. A high success on "Ask what the prize draw is" books `alien_neptune_burger`
- Four long stories (all `after`-wired, once a life, adults, endings clear the working flags; `tests/test_long_stories.py`): `events/song_contest/` (what you prepare opens options on stage; in the final, `song_juries`, the factions in `JURIES` give points by real standing, `engine/song_contest.py`: `{jury_scores}` text and a roll modifier), `events/roundabout_expedition/` (companion `trip_with_*` and supply flags are lost on failures; `trip_going_round` is the second try; never say who keeps the middle), `events/secret_letters/` (faction neighbours; needs Doreen and Mr Pemberton met; `letters_lie` changes later options; ends in `street_romance`) and `events/appliance_march/` (an appliances folder; `march_joined`/`_leader`/`_talker` are `choice_sets`; the toaster flags open options). Each outcome flag has an achievement and a balance line
- Story chains with flags: the sentient toaster (`invent_sentient_toaster`) can be adopted. Success sets `pet_toaster` (helpful events), failure sets `toaster_grudge` (sabotage events), all in `events/sentient_toaster/`. Both flags are traits that make that folder twice as likely; some grudge options end it with `-toaster_grudge`
- Moodlets: moods that wear off (`engine/moodlets.py`, list in `engine/data/moodlets.py`). A mood is a `mood_` flag, so cards give and test it like any flag; the `moodlets` table only keeps its last day. They work like traits while they last, and two at once can fuse into a third (`COMBOS`). Cards that need a mood are in `events/moods/`
- The town mystery: once a life, from a day between 20 and 60, one case with six suspects from the fixed cast (`engine/mystery.py`; cases, suspects' facts and confessions in `engine/data/mystery.py`; cards in `events/mystery/`, `{case}` placeholders). The case, culprit and day come from the fate seed, so nothing is saved but flags (`mystery_open`, `clue_<fact>`, `clue_any` for one not found yet, `mystery_solved`/`mystery_unsolved`). `update_mystery()` books each next card itself (no `followup` on them) and waits while the character is away or in a form that can't take the card. `mystery_ending()` tells the truth once it's over
- The town's longer stories: what the mystery, the impostor, the treasure map, the Order of the Left Spoon and the charming stranger share (`engine/town_stories.py`; answers, clues and numbers in `engine/data/town_stories.py`). Each life has one hidden answer per story, drawn from the fate seed and never saved, keyed by the cards' category (`ANSWERS`). An option with `"answer": id` works only if it matches (`truth_level()`), so polls show no odds on it: never show or log the answer before the story is over. Changing an `ANSWERS` list changes the answer of running lives. `play_day()` runs every `update_*` in `TOWN_STORIES` nightly; they book their own next card with `book_story_card()` (none while away) and add to `report["story_news"]`. The impostor (`engine/impostor.py`): one odd moment in the results for each innocent, two for whoever was swapped. The map (`engine/treasure_map.py`): four `map_piece_` flags, any three fit one place. The Order (`engine/society.py`): a tut per wrong manner, three meetings. The stranger: `{con_sign_1}`–`{con_sign_3}` are true signs, for `events/long_con/` only. The wager (`engine/wager.py`) has no hidden answer: `wager_` flags, lost when the channel (not fate) picks a forbidden option, marked on polls by `option_stakes()`. `engine/case_file.py` gathers it all for `/casefile` and the polls, and `makes_sense()` keeps simulated careful voters to answers the clues allow. The quiet town (`events/quiet_town/`) is plain follow-ups: never explain it
- New tables: a brand-new table (`CREATE TABLE IF NOT EXISTS`, with a `game_id`, cleared in `reset_game()`) needs no new schema version; changing an existing table does
- The goose lodger: failing to have the census goose in for tea sets `goose_lodger`, a trait that costs money daily and doubles its folder (`events/goose_lodger/`). Not a pet. Cards there clear it with `-goose_lodger`
- Depression: `depression.py`. Days ending with low happiness (worse with high stress) add `gloom` (a character column); enough sets the `depressed` flag: −2 on rolls (not on `events/depression/` cards, the way out), lower everyday happiness, −1 social a day. Other days ease it, and it lifts at 0. Cards help with `{"gloom": "-3"}` in sets. Debt is the usual cause, so depression must never make debt harder to pay off. Numbers in `constants.py` (`HAPPINESS_TO_ADD_GLOOM`, `GLOOM_TO_BE_DEPRESSED`...); playtester `set gloom 8`; `--lives` reports days depressed
- Ailments: ordinary health and stress knocks in `events/ailments/`, the place to add more ways to lose health
- Debt: `debt_upkeep()` in `daily.py`. Owing under `SMALL_DEBT_LIMIT` is a small daily toll, deeper debt a bigger one, and the toll stops adding stress at `DEBT_STRESS_CAP` (debt alone must never cause "Worn out by stress"). With no wages, parents pay up to `PARENTS_HELP_PER_DAY` off the debt of a character living with them, and housing benefit covers the rent of one who has moved out. Below `MONEY_TO_STOP_PAYING_ITEMS` (0), shop items and memberships (`item_`, `club_` traits) skip their `daily` changes if those cost money (`item_upkeep()`). Ways out of deep debt: `events/crisis/debt_advice.py` (money −60 or less) and moving home in `eviction.py`. Numbers in `constants.py`
- Wants and fears: the character always has one of each (`engine/wishes.py`, list in `engine/data/wishes.py`, kept in the `wishes` table). Each has a `came_true` test (and fears a `conquered` one) run on the day's report after the event; new ones are rolled each new day. Their categories are drawn more often (`WISH_EXTRA_WEIGHT`). A fear can have `lives_with` flags that cost something nightly (geese fear and the goose lodger)
- The recurring cast: a rival, a nosy neighbour, a mentor, an ex, the creepy man in the bunny suit, the porcelain clown, Gerald the hamster and a crazy scientist (`engine/cast.py`, roles in `engine/data/cast.py`, `cast_members` table). Every role but the rival, boss and ex has one fixed `name` for every life (same world each time; `sync_cast()` renames lives that started under an old one), so card text may say Mr Pemberton outright. Met through cards (`{rival}` placeholders, `"cast"` conditions and sets). Their opinion (-5 to 5) adds to rolls on cards that name them; a partner who leaves becomes the ex. Cards in `events/cast/`. A new role also needs a `NAME_FALLBACKS` entry (`engine/data/names.py`). The bunny man (`{bunny}`) is only met with gloom; while met and depressed, he cuts good-day relief and gives −1 on `events/depression/` cards (`taunter()` in `depression.py`, `BUNNY_*` in `data/cast.py`). Never say whether he's real. The clown (`{clown}`) is only met at `events/supernatural/super_car_boot_curse.py` (once a life); that card's options make it a friend, a foe or gone, and `events/cast/clown_*.py` follow on from its opinion. Gerald (`{hamster}`, always that name) is met by a success on `events/pets_and_animals/hamster_escape.py` option a; `events/cast/hamster_*.py` are his helper cards. The talking tree (`{tree}`) is met by a natural 1 on "Bury it in the garden" in `events/adolescence/gossiping_diary.py` (`critical_failure_sets`); `events/cast/tree_*.py` are its cards. Gary the reporter (`{reporter}`, always that name) stays after a mild success on "Admit it was a lie" (`events/adolescence/diary_reporters.py`, `mild_success_sets`); `events/cast/reporter_*.py` are his traps, and they can see him off. The crazy scientist (`{scientist}`) is met in `events/cast/scientist_arrives.py`; `events/cast/scientist_*.py` are their inventions, and the shrink ray leads to the miniature form
- Regulars from other peoples and places, and romance with them: `events/folk/` (fixed names, no standing). A `"partner_name"` in an option's sets names the new partner; `partner_<kind>` flags go with the partner, `lover_<kind>` with the last lover, `child_<kind>` stay for life (`engine/data/romance.py`, traits in `traits.py`)
- The town moves on its own: nightly, two fixed cast members may become pals, feud or court (`engine/town_ties.py`, `engine/data/town_ties.py`, `town_ties` table). Cards in `events/town_life/` use `{"town": {"feud": {"min": 1}}}` and `{feud_a}`/`{feud_b}` (`pal_`, `couple_`)
- Townsfolk and town jobs: `{mayor}`, `{vicar}`, `{landlord}` are filled from `engine/data/posts.py`; setting the post's flag (`new_mayor`...) hands the job on for that life. Named townsfolk have no standing (`events/townsfolk/`); relatives there are honorary only
- The wider town: 14 more fixed cast members (`{dragon}`, `{alien}`, `{lifter}`, `{postie}`, `{cook}`, `{boss}`, `{lawyer}`, `{librarian}`, `{baker}`, `{vampire}`, `{vendor}`, `{wobbles}`, `{fixer}`, `{magician}`; names in `engine/data/cast.py`), each with three `events/cast/<role>_*.py` cards. `{boss}` is random like the rival and forgotten when the job is lost (`sync_cast()`). Family and individual geese are deliberately never cast
- The witch and her stolen powers: `{witch}` is a cast role (cards `events/cast/witch_*.py`; met via `frog_witch_parking` or `super_allotment_witch`). A natural 20 on `cast_witch_grimoire` sets `witch_powers`; then `engine/witch.py` adds a "turn them into a frog" option to every poll (not no-vote, menus, own-events-only forms or away). The target is picked once per day and card and saved (`frog_targets` table), so results show the same name. `{"cast": {role: "frog"}}` removes someone for good (`FROGGED`). Text and numbers in `engine/data/witch.py`, checked like a card
- Stress meltdowns: from `STRESS_TO_RISK_MELTDOWN` stress, the day's event may be a meltdown instead (`engine/meltdowns.py`, called first in `choose_event()`), likelier with every meltdown in the last `SPIRAL_WINDOW_DAYS` (the spiral). Meltdown cards have `"meltdown": True`, are never drawn normally, and live in `events/meltdowns/`; failures there add stress, so one leads to another
- Core factions: neighbours, council, geese and the llama cult have a `draw_share` (`engine/data/factions.py`): the least share of each day's draw their cards get (`keep_factions_around()` in `event_draw.py`), however many other cards exist. The cult's rises to `involved_share` while `llama_follower` or `wanted_cult` (choices, never standing alone). A card counts only if it's in the faction's folder or sets `"faction"`; tag new cards that are about them. A mild result doesn't move core standing. A faction with few cards for a stage will repeat them: add cards, don't raise its share
- Factions and reputation: standing (−10 to 10, per life, `reputation` table) with the vampires, frogs, council, neighbours, geese, appliances and the cult (`engine/data/factions.py`, `engine/factions.py`). A card in a faction's folder (or with `"faction": "cult"`) moves it by the outcome; options can also set `"rep": {"frogs": "+2"}`. Conditions `{"rep": {"frogs": {"min": 4}}}` gate the friendly visits and trouble in `events/factions/`. The goddess Grizelda is a faction whose standing is her favour: altar cards (`events/altar/`, `"faction": None`) raise it with offerings, spend it on boons and track smashes with `altar_smashed_1`/`_2` flags. The Gym Chads (kind, whacky bodybuilders) are a faction too: cards in `events/gym_chads/` all need the `item_gym` membership flag, and training with the membership in `events/activities/gym.py` adds standing
- Faction stories and membership: at most one a life (`had_faction_story`). `update_memberships()` (`engine/memberships.py`, in `TOWN_STORIES`) books a story's first card by a small nightly chance while its conditions hold (`engine/data/memberships.py`, which sets how rare: each membership should be 3–5% of lives in the balance report, whose careful voter never walks out of a story, so a real channel that does will join less often). `after`-wired cards in `events/council_mole/`, `hedge_war/` (neighbours, 10+ cards a playthrough), `vampire_household/`, `pond_party/`; the ending sets `member_<faction>` (a trait), and endings clear the working flags (`mole_`, `battle_`, `household_`, `pond_`; `tests/test_memberships.py`). Each has a `..._member_duties` card (leave or be thrown out) and `member_` options on ordinary cards. In the bin war, battles won and lost (read from the history) sway the claims at `battle_summit` and weapons help the battles they suit (`engine/hedge_war.py`, numbers in `engine/data/hedge_war.py`; keep its weapon table in step with the cards' `text_variants`). The cult's is `humble_ascent/` (`member_cult`, `ascent_` flags, only for followers: `needs_flag` ends a membership when `llama_follower` goes). The user wants it kept separate from the llama path (`events/paths/`): **talk changes to the path through with them first**
- Wanted: a `wanted_<hunter>` flag (hunters in `engine/data/wanted.py`, traits in `traits.py`) makes the day's event sometimes an ambush (`engine/wanted.py`, checked after meltdowns in `choose_event()`), likelier with every ambush survived. Ambush cards have `"ambush": "<hunter>"`, are never drawn normally, live in `events/wanted/`, and need an option that clears the flag. A hunter can have several ambush cards that match why they're hunting with `conditions` (the bailiffs: `ambush_bailiffs.py` after the mural, `ambush_bailiffs_rent.py` otherwise, set by ignored debt letters and eviction notices). The librarians (`wanted_librarians`) come from running in `events/college/library_fine.py`, the governor (`wanted_governor`) from the prison tunnel, and giving up to her on a failure sends the character back inside. `"-wanted_any"` in sets calls off every hunter (Officially Deceased's "Enjoy being dead"). A hunter can close a menu (`closes`: the shopkeeper closes `/shop`)
- Mutations: `mut_` flags that stack, work like traits and each bring their own option (`engine/data/mutations.py`, `engine/mutations.py`). On some polls (`MUTATION_OPTION_CHANCE`, fixed per poll from the fate seed) a mutant gets one of those options added to the event's own. `"mut_random"` on a card gives a new one. Mutations only come from events during a life: a new life never starts with one. The card checker checks the mutations' options too. Cards in `events/mutations/`
- Chases: a temptation card's greedy option books a chase for the next day on success *and* failure (`followup` and `failure_followup`, `in_days: 1`); a chase card's run/hide failures book the last stand (`events/chases/`, `followup_only`, `no_tokens`). Content only: new chases copy that shape
- Strange moods: a follow-up chain in `events/strange_moods/`, once a life (`had_strange_mood`). A fey mood (happy enough) or a fell mood (unhappy; depression makes it likelier) has the channel vote on materials over a poll or two (`fey_*`/`fell_*` flags, `fey_inspired` or `fey_wrong_material` traits), then the creation poll offers the option for the material gathered: success gives an `item_artefact_` trait, failure `gone_mad` (a trait with its own way back). Traits in `engine/data/traits.py`
- Places away from home: `place` and `place_day` on the character (`engine/places.py`, list in `engine/data/places.py`). Cards send them with `{"place": "flumpania"}` in option sets (not the event's own sets, which run after the option's) and back with `"home"`; `"place"` on a card means it's only drawn there, and home cards, meltdowns and menus wait while away. The place works like a trait (`place_<id>` in `traits_of()`). Abroad (Flumpania, via `travel_wrong_flight`): the home job pays nothing and is lost after `DAYS_AWAY_TO_LOSE_JOB`, family is missed, a `job_abroad` job pays there, and a visa follow-up offers citizenship. Time stands still (Lintwold, via `home_back_of_the_wardrobe`): no ageing or home upkeep, home follow-ups are put back a day each day; the way out needs `{"days_away": {"min": 5}}`. A place can have `wilts` flags (no sun in Lintwold: photosynthesis loses health and nothing recovers, `engine/places.py` `wilting()`). A form with `own_events_only` with no card for the place is posted home (`send_home_if_stranded()`), or no card could be drawn. Playtester `set place lintwold`. Galactic Services (`galactic_services`, an alien motorway mall, abroad-style: home job lost after `DAYS_AWAY_TO_LOSE_JOB`) is reached by `critical_failure_sets` `{"place": ...}` on three alien options (`alien_exchange_student`, `alien_chip_shop_saucer`, `alien_stuck_tractor_beam`); a new alien card can do the same. Its way out `services_shuttle_home` opens at 3 days away and sets `escaped_galactic_services` (Last Exit); a `saucer_pilot` can also fly home from the freezer aisle, food court and odd job cards; cards in `events/galactic_services/`
- Going back: a first arrival records a `been_<place>` experience (`places.moved()`), which opens a trip in `events/activities/trips_*.py` (sets the place and `return_visit`; `events/<place>/welcome_back.py` cards need it). Lintwold also needs `wardrobe_here` (an `OLD_HOME_FLAGS` flag), Galactic Services needs `item_saucer` (shop, hidden until `been_galactic_services` and `saucer_pilot`: conditions on a `been_` experience are never shown as locked). A new visitable place needs an experience, a trip option and a welcome card (`tests/test_trips.py`)
- Six more places (each has its own `events/<place>/` folder; `tests/test_new_places.py`): `year_1987` (time stands still; sequels at home are `events/time_travel/` cards with `after` and the `escaped_1987` flag), `open_prison` (in from `events/crisis/day_in_court.py`; out by parole, or by `tunnel_started` and the tunnel, which sets `wanted_governor`), `goose_court` (in by `rep` 6+ or −6 and under, which is what keeps it rare: card weight barely matters, as geese have a guaranteed draw share; standing of 4+ or −4 gives ±2 on every roll there through `CROSSOVERS`), `muddle_junction` (`junction_minister` opens options), `endless_cruise` (nice but drains money and fitness; `cruise_account_suspended` puts a broke character ashore whatever the roll) and `sub_basement` (three `stamp_` flags open `basement_exit_counter`, the fire drill is the safety net; every way out clears the stamps). **A way out needs `failure_followup` to itself in 2 days** (and a "stay" option both follow-ups): a card just seen isn't drawn again until the place's others have been, so without it one failed try costs a week
- The frozen town, the giant snail and the top hats: `events/frozen_town/` (`frozen_striped_cat` sends them to the `frozen_town` place, time stands still; way out `frozen_cat_again` with `failure_followup` to itself), `events/giant_snail/` (three cards wired with `after`) and `events/top_hats/` (a four-day `followup` chain on the `hat_on` flag; keeping the hat gives `item_top_hat`). All once a life; `tests/test_snail_hats_frozen.py`
- Miniature and Thimbledown: `scientist_shrink_ray` sets the `miniature` form (`own_events_only`, `no_money`; cards in `events/miniature/`). The long grass card sends them to the `thimbledown` place (`events/thimbledown/`, abroad-style; every card also needs `"forms": ["miniature"]`). Buttons are the `pocket_buttons` flag, not money. A card that sets the form back to human in Thimbledown must also set `{"place": "home"}`, or no card could happen (`tests/test_miniature.py`)
- The mushroom trip (`events/mushrooms/`): the ring's purple mushroom sends the character to the `toadstool_dream` place (time stands still; `in_their_head` places book no "home" reaction). The story is a fixed follow-up chain, and every dream option needs both `followup` and `failure_followup` (or a way home); `shroom_adrift` is the safety net. Red, blue and yellow only give stats and moods (`mood_golden` is new)
- Ghost, robot, gnome and portrait: forms in `events/ghost/`, `robot/`, `gnome/`, `portrait/`. All are `ageless`, so each needs ways out with no conditions whose `weight_grows` (`tests/test_new_forms.py`). Ghost and robot still get ordinary events, so their crossovers give their own folder ×8 draw weight, or the way out would hardly ever come. Gnome and portrait are `own_events_only` and `no_money`: keep plenty of cards there. Robots heal only through repairs (`events/activities/robot_service.py`). Most amulet owners die once, so `DEATH_COMEBACK` has weights: a new creature there takes its share from the other creatures
- Crossovers: two systems meeting (`engine/crossovers.py`, table in `engine/data/crossovers.py`). A crossover is active while its `when` conditions hold (card conditions, plus the new `{"mutations": {"min": 1}}`) and gives a roll bonus on options in some categories, on cards featuring a cast member, or checking some stats, and/or draw weights. Reactions: a big change today (`REACTION_TRIGGERS`: mutation, form, gone_mad, depressed, meltdown, lost_job, lover, home) has `REACTION_CHANCE` to book a `"reaction"` card (followup_only, `events/reactions/`) for tomorrow, from the first trigger with a fitting card. Forms with `no_mutations` (frog, zombie) can't gain mutations. New systems should add crossovers with the old ones: a number in the table, or an option / `text_variants` with conditions for both halves (the guide's "Extra choices and different words" lists those). A hunter's `easier_to_find` flags add to its ambush chance
- The mischievous demon: after `DAYS_WITHOUT_CHANGE_TO_SUMMON_DEMON` without a big change (`big_change()`: reaction triggers or a change of job, partner, home, children, pets, form or place), Pib moves in (`demon_haunting` flag; `engine/demon.py`, numbers and pranks in `engine/data/demon.py`, the `demon` table keeps the last change day). While there: a nightly prank in the upkeep, his option on some polls (like mutation options), event money won ×`DEMON_WIN_MULTIPLIER` and lost ×`DEMON_LOSS_MULTIPLIER` (doubled losses were the biggest cause of deep debt). He leaves at the next big change or via `-demon_haunting` in `events/demon/`
- Losing items: `"-item_any"` in a card's sets takes the least valuable item the character owns (`engine/items.py`, ranking `ITEMS_LEAST_VALUABLE_FIRST` in `engine/data/items.py`; a test fails when an `item_` trait isn't ranked, so a new item goes in the ranking). Nothing happens with no items. `"-artefact_any"` gives away one strange mood artefact, and `{"artefacts": {"min": 1}}` is a condition. Used by `events/alien_abduction/returned_cow.py` and `events/bureaucracy/dragon_tax_audit.py`
- Natural-20 keepsakes: an option's `critical_success_sets` (same format as `sets`, natural 20 only, applied in `resolve_option()`) gives an item flag on a perfect result, e.g. `item_crown_of_uncle_desmond` from `events/family_chaos/board_game.py`. `critical_failure_sets` is the same on a natural 1 (a faction hit, or `{"age": 30}` to skip years, as in `events/adolescence/dog_lawyer.py` and its follow-up `dog_lawyer_thirty.py`). `mild_success_sets` is the same on a mild success only, `high_failure_sets` on a plain failure only (not mild, not a 1). "Move house" in `events/cast/arch_nemesis.py` uses both to set `rival_neighbour` / `rival_landlord`; their cards are `events/cast/rival_neighbour_*.py` and `rival_landlord_*.py`. A natural 1 on "Say goodbye for good" (`ex_returns.py`) sets `ex_neighbour` (cards `events/cast/ex_neighbour_*.py`), dropped by `sync_cast()` when a new ex arrives (`EX_FLAGS`). All three flags go when `living` changes (`OLD_HOME_FLAGS`, in `resolve_sets()`): a new "lives next door" flag belongs in that list
- Cupid's Charm: `item_cupids_charm` (`CUPIDS_CHARM_FLAG`, trait in `traits.py`); `resolve_option()` rolls a natural 20 for its owner on options in `CUPIDS_CHARM_CATEGORIES` (the juggling ones). Not in the shop: only `events/relationships/cupids_charm_stall.py`. An explicit `roll=` still wins
- The Sad Moon's Second Thought: `item_sad_moons_second_thought` (`SECOND_THOUGHT_FLAG`); `resolve_option()` rerolls its owner's natural 1, `SECOND_THOUGHT_USES` times (`second_thought_used_` flags), and puts a line in front of the narrative. Only from a natural 20 in `alien_lost_property_glove`
- The Flask of Hindsight (`FLASK_FLAG`: no freak mishaps or new injuries) and the Never-Quite-Dark Star (`STAR_FLAG`: happiness floor `STAR_HAPPINESS_MIN` at day's end, half gloom): natural-20 gifts from `time_older_self_visit` and `alien_dating_match`
- Other outcome texts: an option's `text_variants` (conditions plus replacement texts, first fit wins) changes only the words, e.g. who reads the eulogy in `events/bureaucracy/legally_dead.py`. That card's natural 1 gives the `haunted` trait, lifted by the `/activity` card `events/activities/exorcism.py`
- The Phoenix Amulet (was the Ankh; renamed in schema 7): `item_phoenix_amulet` (`PHOENIX_FLAG`; shop `big_purchase`, rare `events/phoenix_amulet/` stall). `cheat_death()` (`engine/phoenix_amulet.py`, called in `play_day()` before `_new_day()`) undoes any death once: health `PHOENIX_HEALTH`, and a random comeback from `DEATH_COMEBACK` in `engine/data/phoenix_amulet.py` (mutation, frog, zombie, a trait). `report["phoenix"]` says how
- Henchperson: hired by `/activity` (`has_henchperson` flag, a trait with wages; name and loyalty in the `henchperson` table, `{hench}` in card text). `take_the_fall()` (`engine/henchperson.py`, right after the roll in `play_day()`) turns a high failure or natural 1 into costs only, −1 loyalty (quits at 0), and dies instead of the character on a deadly 1. Cards change loyalty with the `hench_loyalty_up`/`_down` flags (used up by `sync_henchperson()`; a flag can't stack, so one per option is +1). Numbers in `engine/data/henchperson.py`; cards in `events/henchperson/`
- Spreading disasters: a fire, flood, snails or rumour (`disaster_<id>` flag, level in the `disasters` table) that costs more and spreads further every night until a card clears the flag; past its last place its finale happens (`engine/disasters.py` `spread_disasters()`, run with the upkeep; list and numbers in `engine/data/disasters.py`). Cards make it worse with the one-off `spread_<id>` flag. Fire and flood put each other out. Paused while away. Cards in `events/disasters/`
- Car and house trouble: `disaster_car`, `disaster_damp`, `disaster_roof` are spreading disasters with a `needs` flag (lose the car or `home_owner` and it ends). Cards in `events/car/` and `events/house/` (the `item_car` and `home_owner` traits draw them more), repairs in `events/activities/garage.py` and `builder_*.py`
- Investing: `engine/investments.py`, pots and numbers in `engine/data/investments.py`, values in the `investments` table. A card puts money in with `invest_<pot>` (cost = the pot's stake, a test checks) and takes it out with `cash_out_<pot>`; synced after menu choices and nightly
- Small inconveniences: `events/inconveniences/` (one-off nuisances; two have `after` comebacks)
- Everyday hardships: `events/life_admin/` (wallet, insurance, internet, waiting list...); work crises are in `events/work/` (restructure chain, new managers, strike)
- Injuries: `inj_` traits (`engine/injuries.py`, listed in `engine/data/traits.py`). A failure costing `HEALTH_LOSS_TO_RISK_INJURY`+ health may leave one (`INJURY_CHANCES`, rolled in `resolve_option()`); each takes `MAX_HEALTH_LOST_PER_INJURY` off `max_health()`. `"-inj_any"` in sets heals one (the physio activity, `events/activities/physio.py`); `{"injuries": {"min": 1}}` is a condition
- The last act (old age): `engine/twilight.py`. From `AGE_TO_BE_FRAIL` a nightly chance of a health scare (list in `engine/data/twilight.py`, halved when fit); the old-age death chance is doubled when frail and halved when hale (`old_age_factor()`). Senior cards in `events/twilight/`; their big successes set `bucket_` flags, and `BUCKET_DREAMS_TO_GET_ACHIEVEMENT` of them earns Bucket List
- Freak mishaps: every night `CLOSE_SHAVE_CHANCE` of a near miss (`engine/mishaps.py`; `MISHAPS` in `engine/data/mishaps.py` maps each death to its near miss). That sets the `on_borrowed_time` flag and books `shave_morning_after`; while it lasts, `MISHAP_CHANCE` a night that the same thing (`close_shaves` table) kills them. Nobody dies of one before that card is played. Cards in `events/close_shaves/` clear the flag. Both chances are likelier when run down, rarer when fit. It keeps careful play from always reaching old age: the target is old age in at most 50% of lives (`--balance` "Died of old age"). Each mishap is in the death collection
- Portraits and the gallery: admins give characters a picture with `/portrait` (`portrait_pictures` table, kept across lives; files in `data/images/portrait_<game>_<id>.*`). `engine/portraits.py` `featured_portraits()` matches a card to characters in `engine/data/portraits.py` by placeholder, whole word, folder or ambush hunter; the poll shows the first with a picture (`show_portrait()` in `game/identity.py`). `play_day()` saves who appeared (`appearances` table, cleared each life) for `/gallery`. A new named character is one entry in `PORTRAITS`
- Best friend: one at a time, the `best_friend` flag plus `friend` in `cast_names`. A card gives a named one with `{"flags": ["best_friend"], "friend_name": "Glorp"}` in an option's sets (usually `critical_success_sets`); the first one stays, so that card needs a `text_variants` line for a character who already has one. Only promise a "best friend" in text where the outcome sets the flag
- Life experiences: a plain record of things that happened and stay true for the life, like learning to drive (`engine/experiences.py`, list in `engine/data/experiences.py`, `experiences` table with the day). They never touch rolls, stats or draws: cards give one with `{"experiences": ["driving"]}` in sets (`"-driving"` takes it away) and need one with the same in conditions (`["-driving"]` on cards that teach it). Use them instead of flags for a skill or milestone that options depend on; the card checker refuses unknown ids. Playtester `set experiences driving`. `degree` is given by `college_graduation_goose` (an event-level `sets`) and opens `college_graduate_job_offer`
- Everyday sequels (800): `events/<category>/after_<event id>.py` (`_well`/`_badly` for the other outcome) and `then_<event id>.py` (part three, following an `after_` card). Each follows one option's `win` or `loss`, has `"once": True` and `"can_wait": True` (steps aside for any other booked card, and doesn't reset `quiet_days()`, so bigger consequences still get their boost), and repeats its source's state conditions (job, partner, flags...). Their text must be true for all three results of that outcome
- Story chains and the past: the history table keeps each day's event, the option picked (`option_key`) and the outcome, wiped with each new life. Card conditions `{"happened": [{"event": id, "option": key, "outcome": "win"}]}` and `{"not_happened": [...]}` read it (`engine/past.py`, words in `engine/data/past.py`), so a card can follow a past event without flags. Every option has a `key` (its label in lower case with underscores, or an explicit `key`); use it, never the label, in these conditions. The card checker refuses unknown events, options and outcome words. A card says what it follows on from with `"after": {"event": id, "option": key, "outcome": "win", "in_days": 1}` (or a list): `engine/chains.py` books it when that happens (in `play_day()` and menu choices), so part three of a story never touches part two. A card with `after` is `followup_only`; several cards can follow one event to branch on the outcome. `events/heist/the_crew.py` is the example. Writers who don't code write **YAML story files** in `stories/` (`events/story_files.py`): one file is one story, its cards get the story's name in front of their ids, `text`/`when`/`outcomes` are friendly names for `description`/`conditions`/the six texts, and everything else is the card format of `events/__init__.py`. Short ids of the same story in `after`, `followup` and `happened` are completed. The loader keeps `+1`, `-S` and `yes` as text (not numbers or booleans) and refuses a key written twice; files starting `_` are ignored (`stories/_example_story.yaml` is the template, tested to pass the checker). The writers' guide is `docs/story_writing_guide.md`: update it when the format changes. Writer tools are in `writer_tools/`: they load the game with `LIFE_SIMULATOR_LENIENT=1` (`events.LENIENT`, set only by `writer_tools/__init__.py`) so a broken story is reported instead of stopping the import; everything else stays strict. Drafts are story files starting with `_`: the checker, map and playtester `--story NAME [--path "1:win, 2:loss"] [--set partner=dating]` (`playtester/story_run.py`) work on live stories only, the checker and map on drafts too. Keep the writers' guide current when a tool or the format changes. `LIFE_SIMULATOR_STORIES` points the loader at another folder (the tests use it)
- Jobs: the `has_job` flag (`JOB_FLAG`, `has_job()`), never `income` alone: side businesses pay without being a job. A card that gives a job sets the flag with the wage (`{"flags": ["has_job"], "income": 10}`); setting a wage of 0 drops it (`resolve_sets()`). Schema 11
- University: `engine/day.py` books the decision on the 18th birthday (`AGE_TO_DECIDE_UNIVERSITY`); the `student` flag, set by getting in on `events/college/university_decision.py` and dropped by `college_graduation_goose`, which is `followup_only`: `engine/university.py` books it `UNIVERSITY_DAYS` ahead for any student without one (so it also frees anyone stuck). The `student` flag is a trait that draws the college folder far more often. College cards need `"flags": ["student"]`
- Conditional stats: `academics` (teens, and young adults with no job) and `job_performance` (anyone with a job), 0–100, in `engine/conditional_stats.py` (`stat_is_active()`, `stat_counts()`, `stat_is_shown()`). Job performance without a job is hidden, ignored by effects and roll checks, and resets to 50 nightly. Academics are kept after school as qualifications (`STATS_KEPT_WHEN_OFF`): frozen, still changed and checked by cards (courses, interviews), shown once off 50. Both add to wages (`WAGE_SHARE_PER_POINT`, `stat_wage_bonus()`), and academics make a card's absolute `income` set pay more or less (`income_offer()` in `effects.py`, `OFFER_SHARE_PER_ACADEMICS_POINT`). The recap saves them empty on days they're hidden. Schema 10
- Lasting marks: choices move where stats settle (`engine/marks.py`, numbers and words in `engine/data/marks.py`, `marks` table). `note_marks()` counts what each event or menu choice did to a stat; `fade_marks()` takes `TYPICAL_CHANGE_PER_DAY` off nightly, and `POINTS_TO_GET_MARK` past that shifts its `STAT_DRIFT` normal. If card effects get much more or less generous, re-measure the typical push
- Fitness: a 0–100 stat (starts at 50, fades without training). 70+ gives +1 on rolls that check health and faster healing; 25 or less gives −1. Numbers in `constants.py` (`FITNESS_TO_BE_FIT`, `DAYS_TO_LOSE_FITNESS_POINT`...)

## Adding an event card

Before writing any card, read `docs/lore_for_card_writers.md` and check
the card against it (tone, what stays unexplained, who appears). Give a
new recurring oddity an entry there and in `docs/lore.md`.

1. Copy a similar card in the right `events/<category>/` folder. A new
   category is a new folder with an empty `__init__.py`. Cards load
   automatically: there's no registry to edit.
2. Follow `events/__init__.py`. The rules people miss most:
   - `id` is saved in game state: never rename it once played
   - every option needs **all six** outcome texts (`critical_failure`,
     `failure`, `mild_failure`, `mild_success`, `success`,
     `critical_success`), and they must agree with `sets`,
     `failure_sets`, costs and `deadly`
   - effects use sizes (`"+M"`, `"-S"`), not raw numbers, unless it's a
     deliberate wild card. Bad values are costs and always happen
   - the game is meant to bite: about 15% of cards have a `deadly` option,
     and natural 1s often carry plain-number penalties
     (`"critical_failure_effects": {"stress": 30}`, `=N` only for the worst).
     Plain numbers are ints (`-110`), never strings; `money_lost` refuses `"=0"`
   - an outcome text with a bill, a fine or something of the character's
     broken or taken needs `money_lost` for that result; one where they
     are paid, tipped or find money needs `money_gained` (or a money reward)
   - an outcome text that leaves the neighbours, the council or mayor (a
     fine, a plaque), the geese (not a goose just stealing something) or
     another faction pleased or annoyed needs `standing`
     (`{"failure": {"neighbours": "-1"}}`), 2 for the whole street or real
     damage. Cards in the faction's own folder already move it by the outcome
   - keep at least two options with no conditions and no money cost
   - most cards have 4 options, but 2 to `MAX_OPTIONS` (7) is fine
   - a text about the character's boss or job needs a job condition
     (`"flags": ["has_job"]`) or a `text_variants` entry for
     `"flags": ["-has_job"]`; trouble at work needs `performance_lost`
   - the same goes for anything else a text takes for granted: a car
     (`item_car`; the `driving` experience is only a licence), children, a pet (no species, so say "a neighbour's
     cat"), a partner, `living`, university, being at school
   - `{partner}`, `{child}`, `{pet}`, `{friend}` need conditions that make
     sure that person exists
   - cards call back to each other: before writing one, look for a past
     card it could follow (`after`), remember (`text_variants`) or open a
     choice from. A callback must be true every time it shows: check which
     option **and** outcome set it, and what may have changed since
   - a `happened` **list** needs every entry. For "any of these picks",
     write one variant each, or one entry without `option`
   - `sets` covers a mild success too, and an event-level `sets` or
     `followup` runs whichever option won: put them on the options when one
     of them ends the story
   - a story that ends for good (a death, a wedding, an inheritance, a
     record broken) needs `"once": True`, or a text that survives a repeat
   - `was_<form>` flags are set on *becoming* that form, so a "you used to
     be a..." line also needs `"form": ["human"]`
3. If the card books or follows another, run
   `python -m writer_tools.story_links` to update the "Story links"
   comments (never edit them by hand).
4. Run `python -c "import engine"`. `engine/cards.py` checks every card on
   load and fails loudly on mistakes.

## Running and checking

Use the venv: `.venv/Scripts/python.exe` (Windows). Checks are the card
checker, a small `pytest` suite for the engine's rules (`tests/`) and
seeded playtester runs.

```
.venv/Scripts/python.exe -c "import engine"                    # load + check all cards (<1s)
.venv/Scripts/python.exe -m pytest                                # unit tests of the rules (<2s)
.venv/Scripts/python.exe playtest.py --help
.venv/Scripts/python.exe playtest.py --play                       # play by hand as on Discord: no draw, ids or testing commands (split screen)
.venv/Scripts/python.exe playtest.py --lives 5 --seed 1 --no-log    # whole-life summary (~20s)
.venv/Scripts/python.exe playtest.py --auto 60 --seed 1 --no-log    # 60 simulated days
.venv/Scripts/python.exe playtest.py --balance 500 --seed 1         # balance report: % of lives where X happens (~30 min on a 4-core laptop)
.venv/Scripts/python.exe playtest.py --date 2026-10-31 ...          # test a season
.venv/Scripts/python.exe playtest.py --story heist --path "1:win"   # play one story card by card
.venv/Scripts/python.exe -m writer_tools.check_story                # check story files (drafts too)
.venv/Scripts/python.exe -m playtester.games_check                  # games can't see each other (<1s)
.venv/Scripts/python.exe -m playtester.emoji_list                   # rewrite docs/emoji_list.md after changing an emoji
```

- Unit tests (`tests/`) test rules, not code details: outcome levels,
  the modifier cap, debt tolls... Use constants from `engine`, never
  raw numbers, so they survive rebalancing, and seed `random`. The
  `character` fixture in `tests/conftest.py` is an average character in
  an in-memory database (game 1, a fresh life each test).
- At the interactive prompt, `sql` lists the tables and `sql <query>` runs
  any query on the playtest database (`:game` is the current game id), to
  look at saved state mid-game.
- `--seed` makes runs repeatable. For refactors, compare the output
  before and after with the same seed: it should match exactly.
- A seed only replays on the same code. Each log header has its
  `Replay` command and `Code` commit: check out that commit to replay
  an old log.
- `--lives 20` takes about 2.5 minutes. Run long simulations in the
  background.
- `--balance N` plays N independent lives over every CPU (`--jobs`) and
  writes `logs/<time>_balance<N>_seed<S>.md`: how often each system,
  form, place, flag, card and death shows up, with targets
  (`HIGHLIGHTS` in `playtester/balance.py`) marking what's too common or
  rare. It ends with every flag in the game (grouped as in
  `docs/flags/`) and the share of lives that ever had it, 0% included.
  Each life is its own game, so the report is the same for any
  `--jobs`. A new system should add its line to `HIGHLIGHTS`.
- Only one `--balance` runs at a time on a computer, whatever the
  folder or session (`playtester/run_lock.py`). A second one stops at
  once and says what holds it: wait for it to finish. Never work round
  the lock or stop someone else's run.
- Pass `--db <scratch path>` or `--no-log` so test runs don't touch
  `data/playtest.db` or add files to `logs/` unless a log is wanted.
- The bot itself needs a Discord token. Don't start it unless asked.
- The database has a schema version (`SCHEMA_VERSION` in
  `database/schema.py`). A table change raises it and adds an upgrade
  step to `UPGRADES` (e.g. `ALTER TABLE ... ADD COLUMN`), so running
  games keep their file. A version with no upgrade step is refused.

### Code checks (pre-commit)

Dev tools are in `requirements-dev.txt`; settings in `pyproject.toml`
and `.pre-commit-config.yaml`. Each commit runs Ruff (lint with fixes,
then format), the card checker, the unit tests, the games check, an "engine/ doesn't
import Discord or game/" check and mypy. GitHub Actions (`.github/workflows/checks.yml`)
runs the same hooks on every push and pull request, plus a seeded
playtest, so it must stay green. Dependabot (`.github/dependabot.yml`)
updates only the GitHub Actions, monthly. Python packages are updated by hand.

```
.venv/Scripts/pre-commit.exe install              # once per clone
.venv/Scripts/pre-commit.exe run --all-files      # everything, by hand
.venv/Scripts/ruff.exe check --fix . ; .venv/Scripts/ruff.exe format .
.venv/Scripts/mypy.exe                            # files come from pyproject.toml
```

- If a hook changes files, the commit stops: `git add` and commit again.
  Never skip hooks with `--no-verify`.
- A field written twice in one card silently keeps only the last one
  (git merges do this); `tests/test_cards.py` fails when it happens.
- Long lines (E501) and "ambiguous" characters (× –) are allowed on
  purpose: card text stays on one line.
- `engine/` (and `events/__init__.py`) and `playtester/` are fully typed
  and mypy is strict there: every new function needs type hints.
  `game/` and `database/` are still lenient; type them next and add them
  to the strict list in `pyproject.toml`. (The venv's mypy also flags two
  discord.py calls in `game/commands/admin.py`; the pre-commit hook has no
  discord.py, so it doesn't.)
- Cards, options, the character, results and the `engine/data/` tables
  stay plain dicts; their shapes are TypedDicts in `engine/types.py`
  (`Event`, `Option`, `Character`, `RollResult`, `DayReport`...). A new
  card field, character column, report key or data field goes there too:
  `cards.py` refuses card fields it doesn't list. mypy catches a wrong
  `event["key"]`, not a wrong `event.get("key")`. For a key held in a
  variable use `stat_value(character, stat)` (helpers.py) or a `cast`.
- Keep Ruff and mypy versions the same in `requirements-dev.txt` and
  `.pre-commit-config.yaml`.
- Add pure-reformat commits to `.git-blame-ignore-revs`.

## Conventions

- **Every life is independent.** Choices must be felt in the *current*
  run. Never make, or suggest, a mechanic where one life affects a later
  one (standing, endings, grudges, people or places carried over). The
  one exception is what a new life already inherits from the last: the
  heirloom (and the money share that comes with it). Records that don't
  change play (the hall of past lives, the death collection) are fine.
- Plain, friendly British English everywhere (colour, neighbour,
  flavour), in code comments, docstrings and card text alike. Docstrings
  explain *what it's for* in simple words.
- Many players don't have English as a first language: card text uses
  everyday words, no hard idioms, and speaks to the player as "you".
- `engine/` must never import Discord or `game/`. The playtester relies on
  that, and a pre-commit hook checks it.
- New public engine/database functions get re-exported through the
  package's `__init__.py` star imports. Keep the file map in the
  docstring current.
- Balance numbers go in `engine/data/`, not inline in logic.
- Names say what they hold without reading the code around them. A number
  you build up to is `X_TO_GET_Y` (`STREAK_DAYS_TO_GET_TOKEN`); a
  threshold names the stat and the state (`FITNESS_TO_BE_FIT`, not
  `FIT_FROM`); give the unit or rhythm (`_DAYS`, `_CHANCE` for 0–1,
  `_FACTOR`, `_PER_DAY`). `Y_PER_X` is only for an amount you get for
  each X (`SCORE_PER_DAY`). Counts are `voter_count`, characters
  `character_before`/`character_after`, and a dict with a meaning gets
  a type alias in `engine/types.py` (`VoteCounts`, `StatChecks`).
- Emojis the code prints are named by meaning in `engine/data/emojis.py`
  (`EMOJI.ROLL`); never type one into the code (`tests/test_emojis.py`
  fails). A data-table entry (mood, form, faction, cast member...) keeps
  its own `emoji` field. A new meaning gets its own name, even when it
  shares an emoji today. After changing or adding any emoji, run
  `python -m playtester.emoji_list`; emojis considered and not picked go
  in `engine/data/emoji_alternatives.py`.
- Commit messages: a short title, then a `-` bullet list of what changed
  in player terms. **No `Co-Authored-By: Claude` line.**
- Branch names start with the kind of change: `feat/` (new features or
  mechanics), `refactor/` (no change to the mechanics), `content/` (new
  cards and other content, no mechanics change) or `gitclean/` (fixing
  git mistakes), e.g. `content/haunted_fridge_cards`. Mixed changes take
  the prefix that matters most to players. PR titles, descriptions and
  comments say what the change does, and every PR description and comment
  under a PR opens with a short header of that kind ("Refactor for
  readability", "Event cards added", "New feature: ...", "Git cleanup: ...").
- Pull requests target `main`. If one is stacked on another branch,
  change its base to `main` before merging: merging into a branch that
  is already merged leaves the work out of `main` (this lost six token
  actions and strange moods once).
