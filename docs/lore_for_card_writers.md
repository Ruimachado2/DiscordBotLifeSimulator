# Lore for card writers

The rules that keep new cards consistent with the world. The player version
is `lore.md`: read it first for what each thing is. This file says how to
write it.

Check every new card against this file. If a card adds a new recurring oddity
(a creature, group, place or person who keeps coming back), add an entry here
and a player-facing one in `lore.md`.

## General rules

- **Stay vague.** If the lore leaves something open, the card does too. Hint
  freely, never explain.
- **Small and petty beats grand and dark.** Curses ruin your toast, not your
  bloodline. Menace is social or silly, never gory.
- **Ordinary people take the strange in their stride.** Nobody in town is
  surprised by geese, frogs or a talking toaster.
- **The cast are the same people every life.** Mr Pemberton (neighbour),
  Sensei Kevin (mentor), Sir Hopsalot, Bobo the Unforgiving, Gerald, Madam
  Elvira, Gary, Doctor Sprocket, Old Agnes Nettle and everyone under "Around
  town" never change; only the rival, the boss and the ex do. Their opinion of the character does start fresh.
- **Never contradict a card already in play.** Search `events/` for the name
  before writing about it.

## The four core factions

The neighbours, the council, the geese and the Cult of the Lesser Llama are
the backbone of the world: every life meets them again and again (the draw
guarantees them a share, `draw_share` in `engine/data/factions.py`).

- A card that is really about one of them is in its folder
  (`events/neighbours/`, `events/bureaucracy/`, `events/geese/`,
  `events/llama_cult/`) or sets `"faction"`. Only then does it count.
- When you want a background official, witness or bystander, use one of them
  before inventing somebody new.
- The cult stays on the edge of a life until the players take it up. An
  option that does must say so plainly and set `llama_follower`; cards about
  a follower's life need that flag, and several should offer a way out
  (`-llama_follower`).

## The family

- Family is never in the cast and never named: just mum, dad and your little
  brother.
- The character has **one younger brother**, and no other brothers or sisters.
  Write "your little brother". Never give them a sister, an older brother or a
  shared bedroom. (Other people's brothers and sisters are fine.)

## The geese

- Geese are the most mysterious people in town. They turn up often, and some
  of them are the same goose again, but **no goose is ever named** in anything
  a player can read, and none is a cast member.
- A goose that comes back is known by a clue (a feather, something it wears)
  and has a character of its own, like the cast. Show the clue every time it
  appears and let the player work it out. Never say "the same goose as
  before" outright.
- Who the recurring geese are is kept in `docs/goose_secrets.md`, which is on
  the maintainer's computer only (git-ignored). Read it if you have it; never
  copy what's in it into a card, a tracked file, a commit or a pull request.
- Never cute and never quite animals: a proud, organised people with long
  memories.
- They take jobs, referee, take the census and hold grudges. A goose king
  exists. Forty geese answer one honk.
- Never explain where they come from or what they want.
- Crossing them can set the geese hunting you (`events/wanted/`).
- The goose lodger (`goose_lodger` flag, `events/goose_lodger/`) is a rude
  housemate, never a pet: it takes, spends and pays for nothing. Keep it petty.

## The Cult of the Lesser Llama

- Cosy, never truly sinister. Its members are polite, persistent and fond of
  leaflets.
- The Lesser Llama values humility, so an offering that's too grand is an
  insult.
- Its menace is social: small curses, a phone that autocorrects to "llama",
  friendly faces at the door.
- Never reveal a Greater Llama. Cult cards set `"faction": "cult"`.

## Grizelda, Goddess of Small Grudges

- Her scale is always small: petty favours, petty grudges, kept for ever.
- Her altar is in the woods (`events/altar/`). Her wrath grows each time it's
  smashed.

## The appliances

- They talk in the manner of their job: toasters are warm and touchy, fridges
  cold and aloof.
- Nobody knows why they're waking up. Never explain it.
- The sentient toaster is either a loyal pet or a grudge holder, never both.

## The Gym Chads

- Bodybuilders: huge, whacky and unfailingly nice. They weep at good lifts, hug
  too hard and take everything to heart. Their menace, if any, is being
  gently, thoroughly sad about you.
- Regulars: Big Winston (softest of them all), Tiny Desmond (not tiny) and
  Bernadette, seventy-one, who could crush a melon with her elbows.
- Cards are in `events/gym_chads/` and need the `item_gym` flag: only gym
  members meet them. Never make them cruel, vain or sneering.
- Never explain how many there are or where they go at night.

## The frogs and the vampires

- Both keep score of how they're treated, and friendly visits need good
  standing.
- Frogs are numerous, damp and oddly political. Vampires are well-mannered,
  old-fashioned and always waiting to be invited in.

- **Sallow House** (`events/vampire_household/`): Lady Sallow (she) is its
  head, gracious and fond of the ceiling. Mr Hobday (he) has been the
  household's human since 1961, bakes seed cake and wields a warming pan.
  The House and the Vampire Hunters' Guild have feuded since 1809, over a
  hat.
- **The pond** (`events/pond_party/`): the frog king wears a bottle top and
  does nothing; the First Frog runs the pond. Mrs Puddock has a ledger and
  reading glasses she doesn't need; Bellows has a party-balloon throat and
  promises every frog a fly. Who wins differs from life to life, so never
  say elsewhere. A clerk in a very small waistcoat writes on lily pads.

## Faction stories and members

- A life gets one of these stories at most (`engine/data/memberships.py`).
- **The Mole**: the character works at the council as "Lesley Binns". Ms
  Hartigan of Room 4 is central; the council's plan is "Tasteful Gravel",
  and there is a Big Stamp.
- **The War of the Wheelie Bins** (`events/hedge_war/`): petty and huge, bin
  lids and hoses, never real harm. The Residents' Emergency Committee, the
  Golden Tape Measure, a Chief's sash made of recycling bags, and a spy from
  number 3 with a very small dog (never named).
- **The Humble Ascent** (`events/humble_ascent/`): a blank beige invitation
  (members show blank cards), a little bell that has a sock in it with an
  elder's name tape, and a far-off bleat when it rings that nobody can agree
  on. Never settle what bleated. The sock is a secret until the story: don't
  mention it on ordinary cards.
- An option for members has `"conditions": {"flags": ["member_..."]}` and a
  key starting `member_`.

## The council and the neighbours

- Play them completely straight. They are the least surprised people in any
  scene, even with a swan on the jury or a llama on the roof.

## The librarians

- Quiet, courteous and relentless. They whisper, they never shout, and they
  never run (soft shoes). Menace is a laminated card with your name on it.
- Their grudge is the moss book and a fine from 1994. Never say what the book
  is really about or why moss.
- They hunt the character after a successful run from the library fine
  (`events/wanted/ambush_librarians.py`); paying, returning the book or
  hiding ends or delays it.

## The man in the bunny suit

- Never say whether he's real, who he is or what he wants.
- Nobody else in a scene ever confirms seeing him. He only appears when the
  character is low.

## The porcelain clown

- It never speaks aloud and is never seen moving. It only turns up somewhere
  it shouldn't be.
- Whether it stays gone is never settled.

## Gerald the hamster

- Always Gerald, never another hamster. Small, dignified and scheming; he
  keeps his word and holds a grudge.
- Never say what's in the rucksack or where the airport arrow leads.

## The talking tree

- Grew from the buried diary, so it knows every secret and all of Year 9's
  poetry. Pompous, earnest and wordy; it takes itself very seriously.
- It never explains how a diary became a tree, and never moves from the garden
  (though it somehow reaches the town hall).

## Gary the reporter

- Always Gary, written "{reporter} the reporter". Cheerful, sleepless and
  completely sure: the character is a lost royal heir and everything
  (gnomes, the moon, flapjacks) is part of the cover-up.
- His traps are daft (disguises, fake awards), never frightening. He is
  never proved right.

## The witch

- Written `{witch}` (she/her), with a `"cast"` condition. One per life.
- Proud, petty and practical: parking, newts, marrows, manners. Never
  wicked, and her worst is turning people into frogs.
- She only turns a human into a frog, so cards that can do it need
  `"form": "human"`.
- Once her powers are stolen (`witch_powers` flag) she has no magic: her
  other cards need `"flags": ["-witch_powers"]`.
- Only `cast_witch_grimoire` gives the powers, and only on a natural 20.
  Keep it that rare. Never explain how magic moves from one person to another.

## The aliens of Cherry Close

- Polite, bureaucratic and customer-service cheerful: clipboards, surveys,
  casseroles, forms. Znarf is the one with the clipboard. They are never
  cruel; their weapons are inconveniences (the Mild Inconvenience Ray makes
  things take slightly longer).
- The street (Mr Pemberton, his ceremonial hat, the topiary swan, Doreen at
  number 14, the fête's gnome cannon) takes the war completely seriously.
  Play both sides straight; the joke is the scale, not the people.
- The saga is `events/street_war/`; it only starts from the glowing review
  going spectacularly wrong. Its flags are cleared at each ending.
- Burger Kraken on Neptune (`events/alien_abduction/neptune_burger.py`) is a
  one-off follow-up to a prize draw win. Never name a real chain.

## The ghost with a patch

- The Department of Records' own ghost: territorial, petty and sarcastic.
  It follows anyone who out-haunts its office (the `haunted` flag).
- It has no name and cares only about its patch.

## Pib

- A nuisance, never evil. He's bored, and boredom is what draws him in.

## The ghost form and Timothy

- Being a ghost is an administrative mistake, never a tragedy. Cards need
  `"forms": ["ghost"]` (`events/ghost/`). Unfinished business is always small:
  a library book, a houseplant.
- Timothy is Death's work experience boy: teenage, apologetic, plastic scythe.
  Death speaks in CAPITALS to him and is patient about it.
- The Department's own ghost (above) is a rival for territory, never a friend
  outright. Don't confuse it with the character's own ghost.

## The robot

- Big Sue's work, or a free trial's. Cheerful and slightly rusty, never cold or
  sinister; the joke is maintenance, not menace. Cards are in `events/robot/`.
- The appliances treat a robot as a relative. Nobody explains whether they are.
- The original parts are kept politely in a box. Never gory.

## Lawn ornaments

- A gnome can't move, speak or be seen to blink (whispering takes everything
  it has). Options are about looking, thinking, leaning and being moved.
  Cards are in `events/gnome/`, with no money effects.
- The committee: a heron, a hedgehog with a lantern and half a cherub. They're
  neighbours on the lawn, not cast. The hedgehog used to be a person; never
  say who.
- Gary is right about gnomes for once, and nobody must ever believe him.

## The paintings in the museum

- They come alive after closing and are vain, kind and gossipy: a duchess with
  a fan, a bishop, a lady with a lute, a shipwreck and half a lemon with a
  grievance. They aren't cast. Cards are in `events/portrait/`, with no money
  effects.
- Never say how many used to be people, or what happened to the drummer boy.

## Mr Smouldersby

- The tax office's most senior inspector, a dragon. Pompous, thorough and
  fond of shiny things. Everyone treats him as an ordinary official.

## Flumpania and Lintwold

- Flumpania is bureaucratic and earnest: visas, forms and very particular
  customs. Lintwold is soft, dusty and dreamlike, and time stands still there.
- Never explain how either one connects to home.

## The toadstool dream

- Never say whether it's a dream or a real place. Whoever set out the sign
  by the mushroom ring is never seen.
- Dream logic, played with good manners: a teaspoon ferryman (Mr Teaspoon,
  proud and touchy), a mushroom aunt (Auntie Spore), a court of single
  socks, the Duke of Elbows and the Grand Cap (ancient, damp, SPEAKS IN
  CAPITALS). Silly and warm, never frightening or gory.
- Only grown-ups meet the ring. Cards are in `events/mushrooms/` with
  `"place": "toadstool_dream"`; no money changes hands and nothing costs
  health, as the character is only lying in the woods.

## Galactic Services

- An alien motorway service station and mall: bright, polite, bureaucratic and
  never cruel. Staff are tired and kind (Kevin at information, a gentle moth
  who manages, a clerk at lost property). The mascot is Pump-Pump.
- It's a place you're left behind in, never taken to: a bad failure (usually a
  natural 1) on an alien card that involves a lift, a beam or a journey. Nobody ever explains how
  the shuttle works or where it really goes.
- Cards are in `events/galactic_services/` with `"place": "galactic_services"`.
  Keep the jokes about service stations (queues, meal deals, loyalty
  schemes), not about space.
- A saucer pilot (`saucer_pilot` experience) may get an option to fly home:
  give it a reason for a saucer to be there (a delivery, a takeaway run, one
  blocking a pump).
- Glorp's forever-warm pebble (`forever_warm_pebble`) is a gift, never a
  weapon: cold-weather cards give it one extra option each.

## 1987

- The Dog and Duck, through the cupboard by the loos. Val the landlady knows
  more than she says: never explain the cupboard or who else has used it.
- The fixed cast may appear younger (Mr Pemberton counting his first bins),
  except Old Agnes Nettle, who is exactly the same age. Never the family.
- Something done there should come back at home: a card in
  `events/time_travel/` with `after` and the `escaped_1987` flag.

## Little Bracing Open Prison

- No bars, no violence, no cruelty: a hedge, a jam rota and trust. Governor
  Thrupp is never angry, only Disappointed (capital D), and that's far worse.
- Regulars: Nigel the Spoon (in for spoons) and Soft Pauline (jam). Crimes are
  petty and seaside-shaped. Adults only.

## The Goose King's Court

- Solemn, ceremonial and about bread. No goose there has a name, only a rank
  (the chamberlain, the colonel). Butter is never mentioned politely.
- The way in depends on standing, so a card must work for a guest and for
  somebody in disgrace. Cards set `"faction": "geese"`.

## Muddle Junction

- A small, proud nation on a platform. Never explain the delay, and nobody
  there says the word. The speaker is sorry, and means it.
- Platform two is eight metres away and entirely foreign.

## The SS Second Helping

- Never sinister outright: everyone is kind, everything is delicious and
  nobody will discuss land. Florian the steward is on the character's side,
  as far as he can be.

## Sub-Basement 9

- The council played straight, nine floors down. Clerks are tired and correct,
  never cruel. The three stamps are the green, the moss (kept by a librarian:
  never say what the moss is for) and the invisible (kept by the ghost with a
  patch).
- Nobody has been to Sub-Basement 10.

## The frozen town and the striped cat

- A white cat, blue stripes, three blue eyes. It never talks. Never say what it
  is, why it does it or whether the ice was a dream.
- The town under ice is home, stopped. Everyone is frozen mid-something except
  the character and the geese, who won't discuss it. Nobody remembers it after.
- Cards are in `events/frozen_town/` with `"place": "frozen_town"`, no job or
  home upkeep. It happens once a life.

## The man with the top hats

- No name and no cast entry: "the man". Cheerful, never cross. Never say what
  he collects. Not Mr Sterling (chairs) or Mr Frost (odd weather).
- Cards are in `events/top_hats/`, a four-day chain using the `hat_on` flag.
  Both of the last card's results must take `hat_on` away.

## The crazy scientist

- Written "{scientist}", and always "they". Cheerful, scorched and careless,
  never cruel: every accident is an honest one.
- Each card is a different invention built from household things. Never say
  where they trained or what the inventions are for in the end.
- They aren't the mysterious mentor: the mentor teaches riddles, the
  scientist sets things on fire.

## Thimbledown and the miniature

- Little folk in the long grass: brave, neighbourly and practical. Things
  there are household bits (matchbox stalls, bottle-top hats, needles).
- Money is buttons (the "pocket_buttons" flag), never pounds. Lintwold uses
  buttons too: nobody has ever said whether that's a coincidence, so don't.
- The enemies are insects. Keep fights slapstick, never gory.
- Miniature cards (`events/miniature/`, `events/thimbledown/`) need
  `"forms": ["miniature"]`, and no money effects. A card that makes the
  character big again in Thimbledown must also send them home.

## The Little Bracing Song Contest

- Held on the pier with two lights and a wind. The town always comes last;
  winning means hosting next year, in the bus shelter.
- Acts come from "every nation within a bus ride": Flumpania, Muddle
  Junction (late, and sorry), the frogs, the delegation from above Cherry
  Close. Rivals are odd and kind, never bitter.
- Song titles are ours. Never use a real song, contest or singer.
- The juries give points by the factions' real standing
  (`engine/data/song_contest.py`). A new faction can join `JURIES`.

## The middle of the roundabout

- The old ring road roundabout, unmown since 1983. Bigger inside than it
  should be, and nobody remarks on it.
- In the middle is a perfect striped lawn, a deckchair and hot tea for two.
  **Never say who keeps it.** Hints are fine, answers aren't.
- The 1983 mowing team are still on their tea break, following the rules. They
  aren't trapped and they aren't sad.
- Pat, the lollipop lady, says very little. The bus driver only shakes his head.

## Doreen and Mr Pemberton

- He measures, she bakes, and they disagree about everything, which is how
  you can tell. Keep it shy and never soppy: nobody says "love" out loud.
- After `events/secret_letters/` (`street_romance` flag) he comes over on
  Thursdays at seven. They still bicker, so their other cards stay true.
  Nobody in the street mentions it.

## The appliances' march

- They leave because they've only seen the sea on a calendar, not out of
  spite. Slow, orderly and terrible at spelling (magnetic letters).
- What they want is small: descaling, a day off, "good morning".
- Some may stay at Little Bracing and run a tea hut. Never explain how
  they go anywhere without being plugged in.

## Inspector Dimmock and the town mystery

- The police are one man: Inspector Dimmock (he/him). Honest, hungry and
  always puzzled. Never clever, never corrupt, never cross for long. He isn't
  cast: he keeps no opinion of the character.
- The case and the culprit change with every life, so no other card may say
  who did it, or that a suspect has a criminal past.
- The crimes are petty and treated as grave: a marrow, a minute, a bell.
  Nobody is ever really hurt, the culprit is sorry (they leave a note) and
  carries on in town as before.
- The suspects' facts (shoes, hand, hours: `engine/data/mystery.py`) are true
  everywhere. Don't write Doreen as a night owl or Big Sue as left-handed.
- Clues are always true. A card in `events/mystery/` that finds one gives a
  `clue_` flag and never says in its text what the clue is: the game does.
- Only those cards may use `{case}`, `{case_story}` and `{case_scene}`.

## The town's longer stories

- **The impostor.** Whoever is swapped changes with every life, so no other
  card may say who it was. The volunteer is polite and proud of the job, the
  real person had a lovely holiday. Odd moments (`SLIPS`) are small. Never
  write one that only an alien could do: innocent people have them too.
- **The treasure map.** What's said of each place (`DIG_SITES`) is true
  everywhere: the library garden is quiet, the Dog and Duck is noisy. Never
  say who buried the treasure.
- **The Order of the Left Spoon** meets beneath the launderette. They tut, and
  never explain. No card says which manners are right, or what the Order is for.
- **Mr Sterling** (he/him) sells warm chairs. He's honest in some lives and a
  crook in others, so outside `events/long_con/` say neither. Same hat always.
- **The quiet town.** Nobody explains it, hints at a cause or remembers it. The
  geese stayed. Don't write a sequel that answers it.
- **The wager** is Mr Pemberton's. He'd love to win, and loves it more to lose.

## The four doors

- One path a life, picked at `path_fork`; never offer a second choice or
  explain the doors. Cards on a path are in `events/paths/` and need its flag.
- A card can lock itself to a path (`"flags": ["path_stage"]`) or shut itself
  to one (`["-path_crime"]`). If it shuts, say so in the guide.

## Regulars of other peoples and places

Fixed names, the same every life, with no opinion and no cast entry:
just write them (`events/folk/`). Vimsy (alien, fond of forms and
casseroles), Uncle Plorp (alien stallholder), Ribbeth (dignified frog),
Lucien Vale (very polite vampire), Clover Stitch (Thimbledown
needleworker), Tansy Moth (Lintwold), Bogdan Spoonwright (Flumpanian soup
maker), Sister Fennel (cult), Ms Hartigan (council, Room 4), Old Mabel
(washing machine) and Stationmaster Quince. No goose ever gets one.

- Pronouns are left out for them: use the name.
- The first six can become partners (`partner_<kind>`) or lovers, adults
  only, and have half-and-half children (`child_<kind>`,
  `engine/data/romance.py`). A card calling one "your partner" needs the
  flag and a `partner` condition.

## The small inconveniences

- `events/inconveniences/`: everyday nuisances, tiny stakes, treated with
  total seriousness. No disasters, deaths or lasting damage.
- **The pineapple lady** has a tartan trolley and a walking stick. No name,
  not cast: she only comes back after a fight over the last pineapple.

## Townsfolk and town jobs

- Write `{mayor}`, `{vicar}` and `{landlord}`, never a name, except on the
  card that changes the job (`engine/data/posts.py`) and its sequels.
  The mayor is "he"; write the vicar without pronouns unless the card knows
  which one it is.
- Townsfolk have no opinion and no cast entry: just use their names
  (`events/townsfolk/`).
- Auntie Dot and Cousin Wilf are **honorary**: never make them real family.
- A change of job should be announced, seen again, and open a choice.

## Around town

All are cast members (`events/cast/<role>_*.py`), written with their
placeholder and a `"cast"` condition.

- `{dragon}` Mr Smouldersby: see his own entry above.
- `{alien}` Znarf: an alien of Cherry Close (see above). Their cards must fit
  however the street war went, or say which ending they need.
- `{lifter}` Bernadette, 71: a Gym Chad; cards need `item_gym`.
- `{postie}` Mrs Dallow: brisk and kind. Some letters aren't written yet.
  Never say how.
- `{cook}` Mrs Crumb: a dinner lady at every stage of life. She remembers
  orders. Never say how she gets there.
- `{boss}`: new with each job, so no particular workplace. Cards need
  `has_job`.
- `{lawyer}` Biscuit: a dog in a tie. He never talks; he whimpers and wags.
- `{librarian}` Mrs Quill: the librarians' rules above apply.
- `{baker}` Doreen at number 14: milk, baking and opinions; Mr Pemberton's
  opposite. She may be away with the aliens during the street war.
- `{vampire}` Mr Ashgrove: courteous and lonely. He waits to be invited in.
- `{vendor}` Mr Frost: odd weather, odd hours, flavours like memories.
- `{wobbles}` Captain Wobbles: nobody else ever sees him.
- `{fixer}` Big Sue: everything gets mended, and behaves differently after.
- `{magician}` Maurice: hopeless at tricks, except the ones that go badly
  wrong. A lodger and acquaintance, never family.

Places and faces from the everyday cards:

- **Little Bracing** is the seaside town (`events/seaside/`): bracing, gully
  and proud of it.
- **Muddle Junction** is where trains stop. Never explain the delay.
- **Puddle FM** is the tiny radio station above the carpet shop
  (`events/local_radio/`).
- **Brenda**, seventy, runs aqua aerobics at the baths
  (`events/swimming_baths/`).
- These are places and local faces, not cast: they keep no opinion of the
  character and need no `"cast"` condition.

## The storytellers

Aunt Marjorie, the Town Clerk, a Man With a Kazoo and the Lighthouse Keeper
turn up only on the first day of a life, to tell it. Never explain who they
answer to, and don't bring them into other cards.

## Goings-on in town

Pals, feuds and courting among the townsfolk are daft and small: hedges,
casserole dishes, flasks. Never involve family or a goose, and write the
lines so that either of the two could be either name.
