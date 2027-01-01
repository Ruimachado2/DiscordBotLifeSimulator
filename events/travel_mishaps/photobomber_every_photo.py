# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   travel_cagoule_in_your_street [travel_mishaps/cagoule_in_your_street.py]: post_them_with_a_caption, print_one_and_frame_it on a win (in 10 to 25 days)
# --- End of story links ---

# The Man in Every Photo

EVENT = {
    "id": "travel_photobomber_every_photo",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Man in Every Photo",
    "description": (
        "Back from the trip, you flick through your holiday photos. In the harbour, the market, the castle, the beach "
        "and the dinner table, in the background, there is the same man in a yellow cagoule, looking vaguely at nothing.\n\n"
        "He is never doing anything wrong. He is just in all of them."
    ),
    "options": [
        {
            "label": "Post them with a caption",
            "description": "'Where's Yellow Cagoule?' The internet will love it.",
            "critical_success": "The post spreads wide. The man himself comments, delighted, and invites you to a small party for people who were in his photos too.",
            "success": "Your friends love it and start looking for him in their own photos. Soon half of them have one.",
            "mild_success": "A few people like it and one says 'Is that my uncle?'. It is not. It's a sweet little moment.",
            "mild_failure": "Only your aunt comments, to say he looks cold. She sends a cardigan to your address, for him.",
            "failure": "Someone points out he's in the background of your hotel's website too. It's more unsettling than funny.",
            "critical_failure": "You tag the wrong man by mistake. A very confused dentist in Leeds begins to reply.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Try to find him",
            "description": "Someone this present deserves a handshake.",
            "critical_success": "You find him at once through a travel forum. He is a retired postman who simply loves the same places. You are friends by tea.",
            "success": "You trace him to a local walking club, who are charmed by your detective work and give you a badge.",
            "mild_success": "You find a man in a yellow cagoule, but it's a different man. You have a nice chat anyway.",
            "mild_failure": "You spend a week sifting through photos online and your eyes begin to see yellow in everything.",
            "failure": "You find a possible match who, when you ask, says only, 'I was never there', and leaves.",
            "critical_failure": "You find him, and he finds your own photos with himself in. There's a long, long silence, and then he smiles.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "+XS"},
        },
        {
            "label": "Crop him out",
            "description": "Your holiday, your frame.",
            "critical_success": "Cropped, the photos look so good that one wins a competition at the library. The man in yellow is an unnoticed footnote.",
            "success": "Cropping works and the photos look cleaner. You feel a very faint pang about it.",
            "mild_success": "Most of the photos improve, but one is cropped so hard you are now only an elbow.",
            "mild_failure": "Without him, the photos feel a little empty. You can't say why, and it bothers you.",
            "failure": "You crop out the wrong thing in three pictures and keep the cagoule in the frame by mistake.",
            "critical_failure": "In cropping, you delete the whole folder. You are left with one photo, of him, from the second day.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-XS", "happiness": "+XS"},
            "critical_failure_effects": {"happiness": -25},
        },
        {
            "label": "Print one and frame it",
            "description": "A holiday souvenir. He did sort of come too.",
            "critical_success": "The framed photo hangs by the stairs and becomes a lovely talking point at every party. Everyone loves 'the cagoule one'.",
            "success": "The frame looks great. Guests ask about him and you tell the story with greater and greater detail.",
            "mild_success": "It's a nice print, if a bit odd. Your neighbour thinks he is your new friend.",
            "mild_failure": "The print comes out with his face much bigger than yours. It's a bit like a portrait of him, with you as scenery.",
            "failure": "The frame arrives broken and, when replaced, the new one has a tiny yellow smudge in the corner.",
            "critical_failure": "You hang it in the hall and spend a week thinking someone is standing in your house, wearing a cagoule.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "money": "-XS"},
        },
    ],
}
