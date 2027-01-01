# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   manor_secret_room [haunted_manor/secret_room.py]: any option except leave_the_bookcase_well_alone (next day); leave_the_bookcase_well_alone on a win (next day)
# May book:
#   manor_last_night [haunted_manor/last_night.py]: any option except pack_your_bags_six_nights_is_plenty (next day); pack_your_bags_six_nights_is_plenty on a loss (next day)
# --- End of story links ---

# The Inherited Manor, part four (after manor_secret_room): Spindle's
# unfinished business, the stolen ruby gravy boat. Leads to manor_last_night,
# unless the character packs up and leaves in peace.

EVENT = {
    "id": "manor_unfinished_business",
    "title": "Spindle's Confession",
    "description": (
        "Spindle finally tells you. In 1823, the Mallow family's priceless ruby gravy "
        "boat vanished during a dinner for a duke. Spindle was blamed, sacked without "
        "a reference, and died of shame (and a nasty cold) that winter.\n\n"
        "He can't rest until his name is cleared. It's the sixth night. Tomorrow the "
        "week is up, and the house will decide what it thinks of you."
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Read him Lady Agatha's diary",
            "description": "The answer must be in here somewhere.",
            "critical_success": "'Hid the gravy boat to spite the Duke. Blamed the butler. Ha!' Spindle weeps silver tears. His name is cleared, in her own hand.",
            "success": "Page 41: Lady Agatha pinched the gravy boat herself and blamed Spindle. He sits down very suddenly. His name is cleared.",
            "mild_success": "Agatha's handwriting is awful, but you make out 'gravy', 'moat' and 'poor Spindle'. It's enough. His name is cleared.",
            "mild_failure": "The important page turns out to be a pressed flower and a shopping list. Spindle tries to hide how disappointed he is.",
            "failure": "You drop the diary in the bath. The ink runs. Spindle watches two hundred years of hope dissolve.",
            "critical_failure": "You read out the wrong diary: your own, from when you were fourteen. Spindle now knows things nobody should.",
            "difficulty": "easy",
            "checks": {"intelligence": 1},
            "conditions": {"flags": ["manor_found_diary"]},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["manor_name_cleared"]},
            "followup": {"event": "manor_last_night", "in_days": 1},
            "failure_followup": {"event": "manor_last_night", "in_days": 1},
        },
        {
            "label": "Search everywhere for the gravy boat",
            "description": "Attics, cellars, the moat. Gloves on.",
            "critical_success": "You find it in the moat, under a very surprised pike. The ruby gravy boat gleams like it was polished yesterday.",
            "success": "After a day of rummaging, you find the gravy boat at the bottom of the moat, wrapped in Agatha's best shawl.",
            "mild_success": "Up to your knees in moat, you find the gravy boat. It's full of tadpoles, but it's the real thing.",
            "mild_failure": "You find a gravy boat in the cellar. It's from a supermarket. Spindle sighs like a sad bagpipe.",
            "failure": "You fall in the moat and find only a boot. The boot has a frog in it. The frog has a cold.",
            "critical_failure_effects": {"health": -20},
            "critical_failure": "You search the chimney and bring half of it down on your head. No gravy boat, lots of soot.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S", "stress": 15},
            "sets": {"flags": ["manor_gravy_boat"]},
            "followup": {"event": "manor_last_night", "in_days": 1},
            "failure_followup": {"event": "manor_last_night", "in_days": 1},
        },
        {
            "label": "Tell him it was two hundred years ago",
            "description": "Gently. Time to move on, Spindle.",
            "critical_success": "Spindle stares, then laughs for the first time since 1823. 'Two hundred years of sulking,' he says. 'How very silly of me.'",
            "success": "Spindle thinks about it for a long time, then nods. He seems lighter. Slightly more see-through, even.",
            "mild_success": "Spindle sniffs that young people have no respect for grudges, but he does stop rattling the cutlery.",
            "mild_failure": "Spindle goes cold, literally. Every radiator in the house freezes. You've hurt his feelings.",
            "failure": "'Move ON?' Spindle howls through every keyhole in the house until dawn. He's not your friend any more.",
            "critical_failure": "Spindle swells to the size of the ballroom and calls you a 'jumped-up scullery maid'. The war is on.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["manor_ghost_cross", "-manor_ghost_friend"]},
            "followup": {"event": "manor_last_night", "in_days": 1},
            "failure_followup": {"event": "manor_last_night", "in_days": 1},
        },
        {
            "label": "Pack your bags: six nights is plenty",
            "description": "Lose the house, keep your nerves.",
            "critical_success": "You leave at dawn. Spindle waves you off and slips a silver teaspoon into your pocket as a keepsake. You'll miss him, a bit.",
            "success": "You hand the key back to Gristle & Gristle. No manor, but you sleep in your own bed tonight, and it's bliss.",
            "mild_success": "You leave, a little sad. The house sulks as you go, but lets you.",
            "mild_failure": "Every door in the house locks itself. 'One more night,' says Spindle. 'Rules are rules.'",
            "failure": "Your suitcase unpacks itself, item by item, while you watch. You're staying for the seventh night.",
            "critical_failure": "The front door bricks itself up. Spindle, furious at the rudeness, says you'll stay and like it.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-manor_heir"]},
            "failure_sets": {"flags": ["manor_ghost_cross"]},
            "failure_followup": {"event": "manor_last_night", "in_days": 1},
        },
        {
            "label": "Act out the dinner of 1823",
            "description": "You've done a murder mystery. This is only gravy.",
            "conditions": {"happened": [{"event": "play_auditions", "outcome": "win"}]},
            "critical_success": "Playing all six guests, you spot who had the gravy boat last: Lady Agatha. Spindle stands and applauds. His name is cleared.",
            "success": "Halfway through the second course the truth falls out: Lady Agatha did it. His name is cleared.",
            "mild_success": "You muddle the guests, but end up at Lady Agatha. Spindle accepts it. His name is cleared.",
            "mild_failure": "You accuse the duke. Spindle corrects your French.",
            "failure": "You cast Spindle as the thief by mistake.",
            "critical_failure": "You drop an invisible gravy boat so convincingly that he has to leave the room.",
            "checks": {"social": 1},
            "sets": {"flags": ["manor_name_cleared"]},
            "followup": {"event": "manor_last_night", "in_days": 1},
            "failure_followup": {"event": "manor_last_night", "in_days": 1},
            "effects": {"happiness": "+M"},
        },
    ],
}
