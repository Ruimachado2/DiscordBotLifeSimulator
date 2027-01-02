# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_phoenix_museum_curator [phoenix_amulet/after_phoenix_museum_curator.py]: say_you_ve_never_heard_of_any_amulet on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# For owners of the Phoenix Amulet (engine/phoenix_amulet.py): a museum wants it back.

EVENT = {
    "id": "phoenix_museum_curator",
    "title": "The Museum Would Like a Word About Your Amulet",
    "description": (
        "A man in an old wool jacket with patches on the elbows is on your doorstep. He's from the City Museum, and he's holding a photograph of an empty glass case with a label that says 'PHOENIX AMULET (on loan to the afterlife)'.\n\n'We'd very much like it back,' he says, staring at your pocket. 'Or to borrow it. Or to touch it.'"
    ),
    "weight": 0.4,
    "conditions": {"flags": ["item_phoenix_amulet"]},
    "options": [
        {
            "label": "Sell it to the museum",
            "description": "Immortality is nice. Money is also nice, and you can spend it.",
            "critical_success": "The man from the museum cries, writes you a very big cheque and names a bench after you. The amulet is gone, safely behind glass.",
            "success": "You agree a very fair price. The amulet goes back into its case, and you go back to being mortal.",
            "mild_success": "You don't get as much as you hoped, but it's a good sum. The amulet is gone.",
            "mild_failure": "The museum turns out to have only eleven pounds and a cloth bag to give. You keep the amulet.",
            "failure": "The curator offers you a lifetime membership instead of money. You keep the amulet, and the awkward silence.",
            "critical_failure": "The man offers to pay you by telling people about you. You shut the door so hard the knocker falls off. You keep the amulet.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+XL", "happiness": "+S"},
            "failure_effects": {"stress": 15},
            "sets": {"flags": ["-item_phoenix_amulet"]},
        },
        {
            "label": "Lend it for one exhibition",
            "description": "Just a fortnight. What could happen in a fortnight?",
            "critical_success": "The show is a success, you're invited to the opening night, and the amulet comes back polished. Free snacks, too.",
            "success": "The amulet draws huge crowds and comes back in a nice box. You get two free tickets.",
            "mild_success": "The amulet comes back with a small sticker on it that says 'Do Not Touch'. You keep the sticker.",
            "mild_failure": "The museum loses the amulet in its storeroom and sends you a copy from the gift shop. The real one is gone.",
            "failure": "A school trip visits the exhibition. The amulet doesn't come back. Neither does one of the children, briefly.",
            "critical_failure": "Thieves break into the museum on the last night of the show. They leave a thank-you note. The amulet is gone.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["-item_phoenix_amulet"]},
        },
        {
            "label": "Ask him what he knows about it",
            "description": "Get the facts before you give anything up.",
            "critical_success": "Over three pots of tea he tells you everything: the old woman, the stall, the eleven previous owners. You understand the amulet better than anyone alive, which is the point.",
            "success": "He tells you the amulet's history over tea. It's fascinating, and only slightly cursed.",
            "mild_success": "You learn a few dates and a very long word. Interesting enough.",
            "mild_failure": "He talks for two hours about the glass case. Not the amulet. The case.",
            "failure": "He tells you all the previous owners, and how they all died the second time. You don't sleep well.",
            "critical_failure": "He tells you the amulet's last owner was him. He'd like it back. He sits on your doorstep until dark.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Say you've never heard of any amulet",
            "description": "Phoenix? Is that a sort of pigeon?",
            "critical_success": "The curator apologises for wasting your time and leaves you a museum pen. The amulet hums happily in your pocket.",
            "success": "The curator doesn't believe you, but he leaves. You keep the amulet.",
            "mild_success": "The curator leaves, slowly, looking back every few steps. You keep the amulet.",
            "mild_failure": "The amulet chooses that moment to glow through your trousers. The curator writes something down.",
            "failure": "You say 'amulet' in a way that sounds exactly like someone who owns one. He's going to tell people.",
            "critical_failure": "You deny it so badly that he calls you a liar, loudly, to the whole street. The neighbours now look at you funny.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Offer him the Baffling Artefact instead",
            "description": "It's certainly something.",
            "conditions": {"flags": ["item_artefact_baffling"]},
            "critical_success": "He weeps. 'We've had a label for this since 1902.' He takes it, pays handsomely and forgets all about amulets.",
            "success": "He turns it over, hears it do whatever it does and takes it, very pleased. The amulet stays with you.",
            "mild_success": "He accepts it on loan to himself, and says he'll be back about the other thing.",
            "mild_failure": "He says the museum has one, and it's bigger.",
            "failure": "It does something at him. He leaves without it, cross.",
            "critical_failure": "It does something very loud and he writes to the council.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-item_artefact_baffling"]},
            "money_gained": {"critical_success": "+L"},
        },
    ],
}
