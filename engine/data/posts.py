"""
Jobs around town that can change hands. A card writes {mayor}, {vicar} or
{landlord} and the game fills in whoever holds the job in this life. An
outcome that sacks or replaces them sets the post's flag, and from then on
it's the second name, for the rest of that life only.
"""

# post: (the flag that changes it, who has it to begin with, who takes over).
# Cards call the mayor "he", so both mayors are.
POSTS: dict[str, tuple[str, str, str]] = {
    "mayor": ("new_mayor", "Odell", "Plumtree"),
    "vicar": ("new_vicar", "Tansley", "Okafor"),
    "landlord": ("new_landlord", "Pugh", "Fernsby"),
}
