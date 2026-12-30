"""
Partners and children from other peoples (cards in events/folk/). A
"partner_<kind>" flag says who the main partner is and goes when they do;
"lover_<kind>" goes with the last lover; "child_<kind>" stays for life.
"""

ROMANCE_KINDS = ("alien", "frog", "vampire", "thimbledown", "lintwold", "flumpania")

PARTNER_KIND_FLAGS = tuple(f"partner_{kind}" for kind in ROMANCE_KINDS)
LOVER_KIND_FLAGS = tuple(f"lover_{kind}" for kind in ROMANCE_KINDS)
