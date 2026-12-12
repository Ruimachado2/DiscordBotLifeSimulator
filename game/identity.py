"""
A life's name and picture (/start, /name): saving the image and
showing it on embeds.
"""

from pathlib import Path

import discord

import database
import engine


# Pictures the admin uploads for a life are kept here (Discord's own
# attachment links expire after a day or so).
IMAGE_DIR = Path("data/images")


IMAGE_TYPES = (".png", ".jpg", ".jpeg", ".gif", ".webp")


IMAGE_MAX_BYTES = 8 * 1024 * 1024


LIFE_NAME_MAX = 80


async def save_life_image(attachment, life):
    """
    Save an uploaded picture or GIF for a life and return its path.
    Raises ValueError with a message for the admin if it isn't usable.
    """

    suffix = Path(attachment.filename).suffix.lower()

    if suffix not in IMAGE_TYPES or not (
        attachment.content_type or "image/"
    ).startswith("image/"):
        raise ValueError("That isn't a picture. Use a PNG, JPG, GIF or WEBP.")

    if attachment.size > IMAGE_MAX_BYTES:
        raise ValueError("That picture is too big (8 MB at most).")

    IMAGE_DIR.mkdir(parents=True, exist_ok=True)

    for old in IMAGE_DIR.glob(f"life_{life}.*"):
        old.unlink()

    path = IMAGE_DIR / f"life_{life}{suffix}"
    await attachment.save(path)

    return str(path)


async def set_life_identity(name=None, image=None, image_url=None):
    """
    Give the current life a name and/or picture (an uploaded attachment
    or a direct https link). Returns an error message, or None.
    """

    character = database.get_character()
    values = {}

    if name is not None:
        name = name.strip()

        if not name or len(name) > LIFE_NAME_MAX:
            return f"The name must be 1 to {LIFE_NAME_MAX} characters."

        values["life_name"] = name

    if image is not None:
        try:
            values["life_image"] = await save_life_image(
                image, character["life"]
            )
        except ValueError as error:
            return str(error)

    elif image_url:
        if not image_url.startswith("https://"):
            return "The image link must start with https://"

        values["life_image"] = image_url

    if values:
        database.set_character(**values)

    return None


def image_attachment(image):
    """(url for an embed, discord.File to send with it or None)."""

    if not image:
        return None, None

    if image.startswith("https://"):
        return image, None

    path = Path(image)

    if not path.exists():
        return None, None

    filename = "life" + path.suffix
    return f"attachment://{filename}", discord.File(path, filename=filename)


def dress_embed(embed, character, large=False):
    """
    Put the life's name on an embed and its picture as a thumbnail (or
    as a big image). Returns the keyword arguments to send it with.
    """

    embed.set_author(name=engine.life_name(character))
    url, file = image_attachment(character.get("life_image"))
    kwargs = {"embed": embed}

    if url:
        if large:
            embed.set_image(url=url)
        else:
            embed.set_thumbnail(url=url)

    if file:
        kwargs["file"] = file

    return kwargs
