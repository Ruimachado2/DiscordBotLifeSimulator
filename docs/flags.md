# Every flag in the game

A flag is a note the game keeps for the life: `has_green_umbrella`, `pet_toaster`.
Cards give flags (in `sets` or `failure_sets`), take them away (a minus in front),
and need or refuse them (in `conditions` / `when`).

**This file is generated.** Don't edit it. After adding cards or stories that use
a new flag, run `python -m writer_tools.flags_doc` to bring it up to date.
To search from the terminal instead: `python -m writer_tools.flags toaster`.

Look here before inventing a flag: one may already say what you want.

- **What it is** comes from the game's own lists (traits, moods, mutations, injuries).
  A flag with nothing there is just a note cards leave for each other.
- **Given by** lists the cards that give the flag. "the game" means no card does:
  the game itself gives it.

147 flags.

| Flag | What it is | Given by | Taken away by | Needed by | Refused by |
|---|---|---|---|---|---|
| `abducted` |  | `alien_abduction` |  | `alien_implant` |  |
| `alien_implant` | Alien implant: Picks up radio and occasionally answers | `alien_implant` |  | `alien_return` |  |
| `altar_smashed_1` |  | `altar_offering` |  | `altar_offering` | `altar_offering` |
| `altar_smashed_2` |  | `altar_offering` |  | `altar_offering` | `altar_offering` |
| `ball_and_chain` | Ball and chain: Grizelda's second warning, clamped round your ankle | `altar_offering` | `altar_ball_and_chain` | `altar_ball_and_chain` |  |
| `banished_pib` |  | `demon_bargain`, `demon_dare`, `demon_homesick`, `demon_party` |  |  |  |
| `best_friend` | Best friend: Someone who always has your back | `cast_clown_best_friend`, `cast_frenemies`, `friend_new_neighbour` | `friend_group_chat` | `friend_group_chat`, `friend_wedding_rings`, `reaction_friend_brings_soup`, `season_festive_secret_gift` | `cast_clown_best_friend`, `cast_frenemies`, `friend_new_neighbour` |
| `bucket_last_duel` |  | `twilight_rival_last_duel` |  |  |  |
| `bucket_memoir` |  | `twilight_memoir` |  |  |  |
| `bucket_reunion` |  | `twilight_old_flame` |  |  |  |
| `bucket_road_trip` |  | `twilight_bucket_list` |  |  |  |
| `bucket_skydive` |  | `twilight_bucket_list` |  |  |  |
| `bucket_summit` |  | `twilight_last_voyage` |  |  |  |
| `bucket_tattoo` |  | `twilight_bucket_list` |  |  |  |
| `bucket_voyage` |  | `twilight_last_voyage` |  |  |  |
| `course_certificate` | Course certificate: A gold sticker, framed, on the wall | `course_exam` |  |  |  |
| `cult_following` | Online cult following: Thousands hang on your every post | `net_post_cult` |  | `net_sandwich_convention` |  |
| `demon_haunting` | Haunted by Pib: A minor demon of mild inconvenience lives here now. A prank a night, winnings doubled, losses up by a quarter, chaos offered | the game | `demon_bargain`, `demon_dare`, `demon_homesick`, `demon_party` | `demon_bake_off`, `demon_bargain`, `demon_dare`, `demon_homesick`, `demon_party`, `demon_supermarket` |  |
| `depressed` | Depression: Everything feels heavy; good days help it lift | the game |  | `cast_bunny_taunts`, `depression_dog_next_door`, `duvet_day`, `gp_waiting_room`, `depression`, `depression_houseplant`, `knock_at_the_door`, `depression_washing_up` | `strange_mood_fey` |
| `disaster_fire` | House on fire: It's spreading. Somebody should do something | `disaster_start_chip_pan` | `disaster_fight_the_fire` | `disaster_fight_the_fire` |  |
| `disaster_flood` | Flooded: The water's rising. Somebody should do something | `disaster_start_dripping_pipe` | `disaster_fight_the_flood` | `disaster_fight_the_flood` |  |
| `disaster_rumour` | A rumour going round: Everyone's whispering. Somebody should do something | `disaster_start_tiny_rumour` | `disaster_fight_the_rumour` | `disaster_fight_the_rumour` |  |
| `disaster_snails` | Snail infestation: More every morning. Somebody should do something | `disaster_start_one_snail` | `disaster_fight_the_snails` | `disaster_fight_the_snails` |  |
| `elected_councillor` |  | `election_polling_day` |  |  | `election_the_nomination` |
| `election_candidate` |  | `election_the_nomination` | `election_campaign_launch`, `election_polling_day` |  | `election_the_nomination` |
| `election_endorsed` |  | `election_campaign_launch` | `election_polling_day` | `election_hustings`, `election_polling_day`, `election_scandal` |  |
| `election_scandal` |  | `election_hustings`, `election_leaflet_war`, `election_scandal` | `election_polling_day`, `election_scandal` |  | `election_polling_day` |
| `election_slogan` |  | `election_campaign_launch` | `election_polling_day` | `election_hustings`, `election_polling_day` |  |
| `escaped_a_chase` |  | `chase_bingo_scooters_2`, `chase_egg_hen_2`, `chase_idol_boulder_2` |  |  |  |
| `escaped_lintwold` |  | `lintwold_way_out` |  |  |  |
| `fell_bones` |  | `strange_mood_fell` | `strange_mood_fell_creation` | `strange_mood_fell_creation` |  |
| `fell_hair` |  | `strange_mood_fell` | `strange_mood_fell_creation` | `strange_mood_fell_creation` |  |
| `fell_teeth` |  | `strange_mood_fell` | `strange_mood_fell_creation` | `strange_mood_fell_creation` |  |
| `fey_bottletops` |  | `strange_mood_fey` | `strange_mood_creation` | `strange_mood_creation` |  |
| `fey_brass` |  | `strange_mood_fey` | `strange_mood_creation` | `strange_mood_creation` |  |
| `fey_glass` |  | `strange_mood_fey` | `strange_mood_creation` | `strange_mood_creation` |  |
| `fey_inspired` | The right materials: The mood is pleased. Their hands are steady | `strange_mood_second_material` | `strange_mood_creation`, `strange_mood_fell_creation`, `strange_mood_fell` |  |  |
| `fey_silver` |  | `strange_mood_fey` | `strange_mood_creation` | `strange_mood_creation` |  |
| `fey_wrong_material` | The wrong materials: Not quite what the mood demanded. It noticed | `strange_mood_fell`, `strange_mood_fey`, `strange_mood_second_material` | `strange_mood_creation`, `strange_mood_fell_creation`, `strange_mood_fell` |  |  |
| `flumpania_grand_duke` | Grand Duke of Flumpania (disputed): Won an election against a swan. The swan disagrees | `travel_wrong_flight` | `flumpania_swan_summons` | `flumpania_airport_desk`, `flumpania_swan_summons` |  |
| `flumpanian_citizen` | Flumpanian citizen: A passport with a turnip on it. No visa ever runs out | `flumpania_visa` |  |  | `flumpania_visa` |
| `goddess_darkness` | Grizelda's darkness: Smashed her altar three times. The lights flicker wherever you go | `altar_offering` |  |  |  |
| `goddess_favourite` | Grizelda's favourite: A petty goddess has decided you're one of the good ones | `altar_boons` |  |  |  |
| `gone_mad` | Gone mad: The mood broke something. Talks to the furniture | `strange_mood_creation`, `strange_mood_fell_creation` | `reaction_mentor_madness_intervention`, `strange_mood_madness` | `strange_mood_madness` | `strange_mood_fell`, `strange_mood_fey` |
| `gym_regular` | Gym regular: Knows every machine by name, and every injury by heart | `activity_gym` | `fitness_gym_injury` | `fitness_gym_injury` |  |
| `had_strange_mood` |  | `strange_mood_fell`, `strange_mood_fey` |  |  | `strange_mood_fell`, `strange_mood_fey` |
| `has_henchperson` | Henchperson: Takes the fall when things go wrong, until their loyalty runs out. Needs paying | `activity_hire_help` | `hench_ambition`, `hench_clumsy`, `hench_poached`, `hench_wants_a_raise` | `activity_hire_help`, `hench_ambition`, `hench_clumsy`, `hench_nans_birthday`, `hench_poached`, `hench_wants_a_raise` | `activity_hire_help` |
| `heirloom_address_book` | Grandparent's address book: Inherited, full of useful friends | the game |  |  |  |
| `heirloom_encyclopaedia` | Dusty encyclopaedia: Inherited from a clever ancestor | the game |  |  |  |
| `heirloom_photo_album` | Family photo album: Inherited memories of a happy life | the game |  |  |  |
| `heirloom_running_shoes` | Lucky running shoes: Inherited from a sporty ancestor | the game |  |  |  |
| `heist_big_cut` |  | `heist_the_offer` | `heist_the_alarm`, `heist_the_crew`, `heist_the_getaway` | `heist_the_getaway` |  |
| `heist_blueprints` |  | `heist_casing_the_joint` | `heist_the_alarm`, `heist_the_getaway` | `heist_the_night` |  |
| `heist_caught` |  | `heist_the_alarm`, `heist_the_getaway` |  |  |  |
| `heist_crew` |  | `heist_the_offer` | `heist_the_alarm`, `heist_the_crew`, `heist_the_getaway` |  |  |
| `heist_has_marrow` |  | `heist_the_alarm`, `heist_the_night` | `heist_the_getaway` |  |  |
| `heist_inside_man` |  | `heist_the_crew` | `heist_the_alarm`, `heist_the_getaway` | `heist_casing_the_joint`, `heist_the_night` |  |
| `heist_pulled_off` |  | `heist_the_getaway` |  |  |  |
| `heist_safecracker` |  | `heist_the_crew` | `heist_the_alarm`, `heist_the_getaway` | `heist_the_getaway`, `heist_the_night` |  |
| `heist_suspected` |  | `heist_casing_the_joint`, `heist_the_crew`, `heist_the_offer` | `heist_the_alarm`, `heist_the_crew`, `heist_the_getaway` |  | `heist_the_alarm`, `heist_the_night` |
| `hench_loyalty_down` |  | `activity_hire_help`, `hench_ambition`, `hench_clumsy`, `hench_nans_birthday`, `hench_poached`, `hench_wants_a_raise` |  |  |  |
| `hench_loyalty_up` |  | `activity_hire_help`, `hench_ambition`, `hench_clumsy`, `hench_nans_birthday`, `hench_poached`, `hench_wants_a_raise` |  |  |  |
| `in_strange_mood` | In a strange mood: Muttering, sketching, staring at doorknobs | `strange_mood_fell`, `strange_mood_fey` | `strange_mood_creation`, `strange_mood_fell_creation`, `strange_mood_fell` |  |  |
| `infamous` | Infamous: Everyone has heard something about you. Nobody knows what | the game |  |  |  |
| `inj_any` |  | the game | `activity_physio` |  |  |
| `inj_bad_back` | Bad back: Lifts with the knees now. Complains with the mouth | the game |  |  |  |
| `inj_bad_knee` | Bad knee: Clicks on the stairs. Hates running | the game |  |  |  |
| `inj_dodgy_shoulder` | Dodgy shoulder: Can't reach the top shelf without a noise | the game |  |  |  |
| `inj_impressive_scar` | Impressive scar: Hurts when it rains. Great at parties | the game |  |  |  |
| `inj_weak_chest` | Weak chest: Wheezes up hills. Catches every cold going | the game |  |  |  |
| `inj_wonky_wrist` | Wonky wrist: Writes like a doctor now | the game |  |  |  |
| `item_artefact_armour` | Bottle-Top Armour of the Last Orders: Ten thousand bottle tops. Clinks. Protects | `strange_mood_creation` |  |  |  |
| `item_artefact_baffling` | A Baffling Artefact: Nobody knows what it is, but it hums nicely | `strange_mood_creation` |  |  |  |
| `item_artefact_bone_flute` | The Sunday Roast Bone Flute: Plays one haunting note. People listen | `strange_mood_fell_creation` |  |  |  |
| `item_artefact_crown` | The Stained-Glass Crown: Light pours through it in colours that cheer | `strange_mood_creation` |  |  |  |
| `item_artefact_hair_tapestry` | The Drain Hair Tapestry: Shows the future, mostly. Smells of shampoo | `strange_mood_fell_creation` |  |  |  |
| `item_artefact_lute` | The Silver Lute of Polite Applause: Made of the good cutlery. Everyone claps | `strange_mood_creation` |  |  |  |
| `item_artefact_orrery` | The Orrery of Small Tuesdays: A brass clockwork model of a week that never ends | `strange_mood_creation` |  |  |  |
| `item_artefact_tooth_throne` | The Throne of Lost Teeth: Sit on it and nothing can hurt you. Nobody visits | `strange_mood_fell_creation` |  |  |  |
| `item_car` | Second-hand car: Always has a lift to offer; petrol isn't free | `shop_big_purchase` | `crisis_car_boot_sale` | `crisis_car_boot_sale` | `shop_big_purchase` |
| `item_gaming_pc` | Gaming PC: Sharpens the mind, swallows the evenings | `shop_big_purchase` | `crisis_car_boot_sale`, `meltdown_smash_it_all` | `crisis_car_boot_sale`, `meltdown_smash_it_all` | `shop_big_purchase` |
| `item_goose_crown` | Crown of the Goose King: The geese bow when you pass. Mostly | `ambush_geese` |  |  |  |
| `item_gym` | Gym membership: Stronger every week (when you actually go) | `shop_new_hobby` | `crisis_car_boot_sale` | `activity_gym`, `crisis_car_boot_sale`, `gym_chads_birthday_cake`, `gym_chads_flex_off`, `gym_chads_gentle_disappointment`, `gym_chads_leg_day_intervention`, `gym_chads_many_hands`, `gym_chads_posing_lesson`, `gym_chads_protein_ritual`, `gym_chads_spotter` | `activity_gym`, `shop_new_hobby` |
| `item_hot_tub` | Garden hot tub: Melts the stress away; the neighbours have opinions | `shop_big_purchase` | `crisis_car_boot_sale` | `crisis_car_boot_sale` | `shop_big_purchase` |
| `item_kitchen` | Fancy kitchen: Cooks like a pro, sets off the smoke alarm | `shop_new_hobby` |  |  | `shop_new_hobby` |
| `item_phoenix_amulet` | The Phoenix Amulet: Cheats death once. Bursts into flame when it does. Nobody rises from the ashes quite the same | `phoenix_mysterious_stall`, `shop_big_purchase` | `phoenix_admirer`, `phoenix_museum_curator` | `phoenix_admirer`, `phoenix_humming`, `phoenix_museum_curator` | `phoenix_mysterious_stall`, `shop_big_purchase` |
| `item_season_ticket` | Season ticket: Every match day is a good day, mostly | `shop_new_hobby` | `crisis_car_boot_sale` | `crisis_car_boot_sale` | `shop_new_hobby` |
| `item_shopkeepers_stick` | The shopkeeper's big stick: Taken from the shopkeeper himself. Nobody argues with you in a queue now | `ambush_shopkeeper` |  |  |  |
| `job_abroad` | A job abroad: Pays while abroad; stays behind when they go home | `flumpania_soup_kitchen` |  |  | `flumpania_soup_kitchen` |
| `lintwold_map` |  | `lintwold_moth_duchess` | `lintwold_way_out` | `lintwold_way_out` | `lintwold_moth_duchess` |
| `manor_found_diary` |  | `manor_secret_room` |  | `manor_unfinished_business` |  |
| `manor_ghost_cross` |  | `manor_first_night`, `manor_unfinished_business` |  |  | `manor_last_night` |
| `manor_ghost_friend` |  | `manor_first_night` | `manor_unfinished_business` | `manor_secret_room` |  |
| `manor_gravy_boat` |  | `manor_unfinished_business` |  | `manor_last_night` |  |
| `manor_heir` |  | `manor_the_letter` |  |  |  |
| `manor_knows_history` |  | `manor_the_letter` |  | `manor_secret_room` |  |
| `manor_name_cleared` |  | `manor_unfinished_business` |  | `manor_last_night` |  |
| `manor_settled` |  | `manor_last_night` |  |  |  |
| `mood_electrified` | Electrified: Hair on end, thoughts at the speed of light | `moods_kite_in_a_storm` |  |  |  |
| `mood_heartbroken` | Heartbroken: Sad songs hit different | the game |  |  |  |
| `mood_humiliated` | Humiliated: Everyone saw. Everyone | `admin_licensed_as_dog`, `celeb_cliff_top_influencer`, `celeb_famous_dog`, `celeb_island_of_mild_peril`, `celeb_magician_volunteer`, `celeb_opera_diva_high_note`, `celeb_weather_presenter_storm`, `celeb_wrong_award_winner`, `date_double_booked`, `date_karaoke_rival`, `family_mum_viral`, `fitness_endless_rope`, `fitness_goat_yoga`, `net_cat_deepfake`, `net_clocktower_selfie`, `net_famous_reply`, `net_influencer_nan`, `invent_dream_recorder`, `invent_homework_robot`, `moods_every_cat_in_town`, `moods_the_meme`, `neighbour_shed_nightclub`, `neighbour_trampoline`, `rel_roller_disco_vows`, `sport_goose_refereed_rugby`, `sport_sentient_egg_race`, `sport_tea_tray_luge` |  |  |  |
| `mood_hungover` | Hungover: Light is the enemy | `activity_night_out`, `friend_book_club`, `night_out_morning_after` |  |  |  |
| `mood_in_love` | In love: Floating slightly above the pavement | `rel_love_in_aisle_five` |  |  |  |
| `mood_inspired` | Inspired: Ideas everywhere, some of them good | `activity_course`, `celeb_astronaut_night_bus`, `invent_dream_recorder`, `invent_homework_robot`, `moods_hearing_the_wifi` |  |  |  |
| `mood_insufferable` | Insufferable: Pumped and smug. Talks about protein a lot | the game |  |  |  |
| `mood_mad_genius` | Mad genius: Hungover and inspired: the dangerous kind of clever | the game |  |  |  |
| `mood_meme` | Living meme: Your worst moment, now with a caption | `net_famous_reply` | `moods_the_meme` | `moods_the_meme` |  |
| `mood_paranoid` | Paranoid: Something is watching. Probably | `moods_hearing_the_wifi` |  |  |  |
| `mood_pumped` | Pumped: Could fight a goose. Might | `activity_gym`, `fitness_rooftop_parkour`, `fitness_sentient_shake`, `sport_tea_tray_luge` |  |  |  |
| `mood_sad_karaoke` | Sad karaoke: Heartbroken and hungover: ballads at 3am | the game |  |  |  |
| `mood_short_circuited` | Short-circuited: Soggy and electrified at once. You can hear the Wi-Fi | the game | `moods_hearing_the_wifi` | `moods_hearing_the_wifi` |  |
| `mood_smells_of_fish` | Smells of fish: Cats follow you. People don't | `moods_fish_market_flood` | `moods_every_cat_in_town` | `moods_every_cat_in_town` |  |
| `mood_smug` | Smug: Unbearably pleased with yourself | `admin_badger_driving_examiner`, `celeb_magician_volunteer`, `celeb_weather_presenter_storm`, `fitness_endless_rope`, `food_chilli_contest`, `invent_ten_minute_time_machine`, `invent_turbo_mobility_scooter`, `moods_the_meme`, `sport_custard_crossing`, `sport_queueing_championship` |  |  |  |
| `mood_soggy` | Soggy: Damp in places that shouldn't be damp | `friend_dare_escalation`, `invent_soup_weather_machine`, `moods_fish_market_flood`, `moods_kite_in_a_storm`, `sport_custard_crossing`, `sport_tug_of_war_tide` |  |  |  |
| `mood_viral` | Going viral: Your phone hasn't stopped buzzing | `celeb_cliff_top_influencer`, `celeb_famous_dog`, `celeb_weather_presenter_storm`, `celeb_wrong_award_winner`, `family_mum_viral`, `net_viral_sneeze`, `net_cactus_challenge`, `net_clocktower_selfie`, `net_dance_trend`, `net_mystery_unboxing`, `invent_jet_trolley`, `invent_rocket_boots`, `moods_every_cat_in_town` |  |  |  |
| `mut_back_eye` | Eye in the back of your head: Nothing sneaks up on you. Hats are hard | the game |  |  |  |
| `mut_gills` | Gills: Breathes underwater, needs a damp towel | `mutation_canal_dare` |  | `mutation_gills_swimming_gala` |  |
| `mut_glowing` | Radioactive glow: Never needs a torch. Shouldn't need a doctor | the game |  |  |  |
| `mut_photosynthesis` | Photosynthesis: Slightly green; lunch is sunshine | the game |  |  |  |
| `mut_precognition` | Precognition: Sees the future, wrong half the time | the game |  |  |  |
| `mut_quills` | Quills: Nobody messes with you. Nobody hugs you either | the game | `mutation_quills_wedding_hugs` | `mutation_quills_wedding_hugs` |  |
| `mut_random` |  | `altar_boons`, `mutation_clinical_trial`, `mutation_glowing_puddle` |  |  |  |
| `mut_rubber_bones` | Rubber bones: Bounces instead of breaking | the game |  |  |  |
| `mut_second_head` | A second head: It's called Gary. Gary has opinions | the game |  | `mutation_gary_wants_a_holiday` |  |
| `mut_telepathy` | Telepathy: Hears thoughts. Everyone's. All the time | `mutation_clinical_trial` |  |  |  |
| `mut_third_arm` | Third arm: Very handy. People stare | `mutation_clinical_trial` |  | `mutation_third_arm_handshake` |  |
| `offered_a_pet` |  | `altar_offering` |  |  |  |
| `open_relationship` |  | `affair_caught`, `affair_playing_the_field`, `affair_wandering_eye`, `reaction_partner_smells_perfume` | `affair_open_invitation` | `affair_open_invitation` | `affair_caught`, `affair_ultimatum`, `affair_wandering_eye`, `reaction_partner_smells_perfume` |
| `paradox_twins` |  | `time_paradox_twins` |  | `time_paradox_meltdown` |  |
| `pet_toaster` | Crumbles the pet toaster: A sentient toaster with your back | `invent_sentient_toaster`, `toaster_kitchen_uprising` |  | `toaster_job_coach`, `toaster_matchmaker`, `toaster_moves_in`, `toaster_night_watch` |  |
| `phoenix_glow` | Faint glow: Rose from the ashes still glowing like embers. Handy in a power cut, awkward on a date | the game |  |  |  |
| `phoenix_whispers` | A voice from the other side: Someone on the other side keeps giving advice. Some of it is good | the game |  |  |  |
| `ruled_by_snails` | Ruled by snails: The snails won. They let you stay | the game |  |  |  |
| `speaks_flumpanian` | Speaks Flumpanian: All three words, and the eyebrows that go with them | `travel_wrong_flight` |  |  |  |
| `spider_bitten` |  | `spider_bite` |  | `spider_powers` |  |
| `spider_powers` | Spider powers: Sticks to walls, lifts cars | `spider_powers` |  | `spider_barbecue_flies`, `spider_ceiling_exam`, `spider_costume_nan`, `spider_optician`, `spider_parliament`, `spider_pigeon_protection`, `spider_rooftop_commute`, `spider_hero`, `spider_villain_pitch`, `spider_web_laundry` |  |
| `spread_fire` |  | `disaster_fight_the_fire` |  |  |  |
| `spread_flood` |  | `disaster_fight_the_flood` |  |  |  |
| `spread_rumour` |  | `disaster_fight_the_rumour` |  |  |  |
| `spread_snails` |  | `disaster_fight_the_snails` |  |  |  |
| `time_traveller` |  | `time_microwave` |  | `time_paradox_twins` |  |
| `toaster_grudge` | Crumbles' grudge: A toaster is plotting against you | `invent_sentient_toaster` | `toaster_big_day_sabotage`, `toaster_first_revenge`, `toaster_kitchen_uprising`, `toaster_smart_home_coup` | `toaster_big_day_sabotage`, `toaster_first_revenge`, `toaster_kitchen_uprising`, `toaster_smart_home_coup` |  |
| `wanted_bailiffs` | Wanted by the bailiffs: Clipboards at dawn. Every knock at the door could be them | `wanted_rude_mural` | `ambush_bailiffs` |  |  |
| `wanted_cult` | Wanted by the llama cult: Hooded figures hum outside the window at night | `wanted_sacred_llama` | `ambush_cult` |  |  |
| `wanted_geese` | Wanted by the geese: Every pond, every park, every honk. They remember | `wanted_bread_of_the_geese` | `ambush_geese` |  |  |
| `wanted_shopkeeper` | Wanted by the shopkeeper: Banned from the shop, and the shopkeeper knows where you live | `wanted_self_checkout` | `ambush_shopkeeper` |  |  |
| `will_written` |  | `twilight_the_will` |  |  |  |
