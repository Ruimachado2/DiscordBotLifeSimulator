# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   college_waddle_signing [college/waddle_signing.py]: sell_the_duck_chapters_to_a_publisher on a win (in 8 to 20 days)
# --- End of story links ---

# The Dissertation Writes Itself

EVENT = {
    "id": "college_cursed_dissertation",
    "stages": ["young_adult"],
    "conditions": {"flags": ["student"]},
    "title": "Your Essay Writes Itself",
    "description": (
        "You left your laptop on all night and your dissertation (your big final essay) has started writing itself. It's now forty thousand words long. You only wrote three hundred.\n\nThe new chapters are mostly about a duck called Professor Waddle. Some of them are surprisingly good."
    ),
    "options": [
        {
            "label": "Hand it in as it is",
            "description": "Professor Waddle deserves to be read.",
            "critical_success": "Your examiners are amazed. The duck chapters are made into a book, and Professor Waddle is given a degree as a special honour.",
            "success": "The top mark. Your tutor's only note is 'More duck.'",
            "mild_success": "A solid pass. The examiners ask who Professor Waddle is, but they don't take marks off.",
            "mild_failure": "The examiners can't decide if it's a serious essay or a children's book. You have to take one course again.",
            "failure": "The university notices that someone else helped write it. The helper is a duck.",
            "critical_failure": "The university decides the duck deserves a degree for it. The duck gets a graduation gown. You have to do the work again.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+L", "happiness": "+M", "academics": "+L"},
            "failure_effects": {"stress": 20, "academics": "-M"},
        },
        {
            "label": "Delete it and start again",
            "description": "Write your own dissertation, like a normal person.",
            "critical_success": "Your new dissertation is brilliant and duck-free. Your tutor frames page one.",
            "success": "Three weeks of hard work and no sleep, but it's all yours, and it's good.",
            "mild_success": "It's fine. A duck sneaks into chapter four anyway, but only briefly.",
            "mild_failure": "You run out of time and hand in something that is mostly the title page.",
            "failure": "The laptop refuses to delete it. It's grown attached.",
            "critical_failure": "The laptop deletes everything else instead: your photos, your music and every essay you've ever written.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+M", "stress": "+M", "academics": "+M"},
            "failure_effects": {"happiness": "-S", "academics": "-S"},
            "critical_failure_effects": {"happiness": -35, "stress": 30},
        },
        {
            "label": "Ask the laptop what it wants",
            "description": "Maybe it has a point to make.",
            "critical_success": "The laptop explains it was lonely. You write the rest together. It's the happiest you've ever been with a machine.",
            "success": "It agrees to write about your actual subject, in return for being charged every night.",
            "mild_success": "It agrees to a compromise: half your subject, half duck.",
            "mild_failure": "It answers only in duck noises. You're not sure that's progress.",
            "failure": "It locks you out and changes your password to 'WADDLE'.",
            "critical_failure": "It emails the duck chapters to your entire department, the dean and your mum.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"appliances": "+1"}},
            "text_variants": [
                {
                    "conditions": {"flags": ["pet_toaster"]},
                    "success": "Your toaster puts in a word. The laptop agrees to write about your actual subject, as a favour between appliances.",
                    "mild_success": "The toaster negotiates. You get your subject, plus one duck per chapter.",
                    "failure": "The toaster and the laptop fall out about crumbs, and you are locked out as a warning.",
                }
            ],
        },
        {
            "label": "Sell the duck chapters to a publisher",
            "description": "There's money in ducks.",
            "critical_success": "Publishers fight to buy it. Professor Waddle becomes a best-selling book and you buy a small boat.",
            "success": "A small publisher takes it. You get a cheque and a free cloth bag.",
            "mild_success": "A local paper prints one chapter. Your nan cuts it out.",
            "mild_failure": "The publisher wants it 'with fewer ducks'. You don't know where to begin.",
            "failure": "The laptop takes you to court for its share of the money.",
            "critical_failure": "A real duck turns up at the publisher's claiming to be Professor Waddle. He gets the money.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+L"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
