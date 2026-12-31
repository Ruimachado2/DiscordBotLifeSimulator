"""
The Humble Ascent: the faction story of the Cult of the Lesser Llama. A
follower the flock is fond of is sent a blank invitation
(engine/memberships.py books the first card), and coming through Ascent Night
makes them one of the flock (member_cult). One playthrough, in this order:

    ascent_the_blank_invitation    nothing written, out of modesty (you can walk away)
    ascent_the_modest_trial        be unimpressive on purpose (ascent_unremarkable, ascent_showy)
    ascent_night_with_bartholomew  mind him until dawn (ascent_friend, ascent_grudge)
    ascent_sister_ottoline         your rival in humility (ascent_ally, ascent_sore)
    ascent_the_sock                why the bell is quiet (ascent_secret, ascent_blabbed)
    ascent_the_great_disagreement  the secret gets out (ascent_trusted)
    ascent_ascent_night            the ending

ascent_member_duties is drawn now and then while the character is a member.
The later cards need llama_follower: leave the flock and the story stops.

Every ending, and the walk-away, clears the ascent_ flags. Never confirm
that there is a Greater Llama.
"""
