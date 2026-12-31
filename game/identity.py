"""
Pictures the admin uploads: a life's name and picture (/start, /name)
and the characters' portraits (/portrait). Saving the image and showing
it on embeds.
"""

import contextlib
from pathlib import Path
from urllib.parse import urlsplit

import discord

import database
import engine

# Pictures the admin uploads for a life are kept here (Discord's own
# attachment links expire after a day or so).
IMAGE_DIR = Path("data/images")


IMAGE_TYPES = (".png", ".jpg", ".jpeg", ".gif", ".webp")


IMAGE_MAX_BYTES = 8 * 1024 * 1024


LIFE_NAME_MAX = 80


IMAGE_URL_MAX = 2000


async def save_image(attachment, stem):
    """
    Save an uploaded picture or GIF as data/images/<stem>.<type> and
    return its path. Raises ValueError with a message for the admin if
    it isn't usable.
    """

    suffix = Path(attachment.filename).suffix.lower()

    if suffix not in IMAGE_TYPES or not (attachment.content_type or "image/").startswith("image/"):
        raise ValueError("That isn't a picture. Use a PNG, JPG, GIF or WEBP.")

    if attachment.size > IMAGE_MAX_BYTES:
        raise ValueError("That picture is too big (8 MB at most).")

    IMAGE_DIR.mkdir(parents=True, exist_ok=True)

    for old in IMAGE_DIR.glob(f"{stem}.*"):
        old.unlink()

    path = IMAGE_DIR / f"{stem}{suffix}"
    await attachment.save(path)

    return str(path)


def is_picture_link(url):
    """
    Is this a link Discord will accept on an embed? A bad one would be
    saved and then make every poll fail to post.
    """

    if len(url) > IMAGE_URL_MAX or any(c.isspace() or not c.isprintable() for c in url):
        return False

    try:
        parts = urlsplit(url)
        host = parts.hostname
    except ValueError:
        return False

    return parts.scheme == "https" and bool(host) and "." in host


async def picture_from(image=None, image_url=None, stem=None):
    """
    The picture to save from an upload or a direct https link: its path
    or link. Raises ValueError with a message for the admin.
    """

    if image is not None:
        return await save_image(image, stem)

    if not is_picture_link(image_url):
        raise ValueError("The image link must be a full web address starting with https://")

    # Phones like to type "Https://", which would be taken for a file name.
    return "https://" + image_url[len("https://") :]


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

    if image is not None or image_url:
        stem = f"life_{database.current_game()}_{character['life']}"

        try:
            values["life_image"] = await picture_from(image, image_url, stem)
        except ValueError as error:
            return str(error)

    if values:
        database.set_character(**values)

    return None


def image_attachment(image, name="life"):
    """
    (url for an embed, discord.File to send with it or None). name is
    the attached file's name: two pictures on one message need two.
    """

    if not image:
        return None, None

    if image.startswith("https://"):
        return image, None

    path = Path(image)

    if not path.exists():
        return None, None

    filename = name + path.suffix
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


async def set_portrait(portrait, image=None, image_url=None):
    """
    Give a character (engine PORTRAITS) a picture from an upload or a
    link. Returns an error message, or None.
    """

    stem = f"portrait_{database.current_game()}_{portrait}"

    try:
        picture = await picture_from(image, image_url, stem)
    except ValueError as error:
        return str(error)

    if image is None:
        # A link replaces any picture uploaded before.
        for old in IMAGE_DIR.glob(f"{stem}.*"):
            _remove_file(old)

    database.set_picture(portrait, picture)
    return None


def _remove_file(path):
    with contextlib.suppress(OSError):
        path.unlink(missing_ok=True)


def remove_portrait(portrait):
    """Take a character's picture away (and its saved file)."""

    for old in IMAGE_DIR.glob(f"portrait_{database.current_game()}_{portrait}.*"):
        # A file still open somewhere stays behind, unused.
        _remove_file(old)

    database.set_picture(portrait, None)


def portrait_for(event, character):
    """
    The character the poll shows a picture of: (portrait id, image), the
    first one this card features who has a picture, or (None, None).
    """

    pictures = database.get_pictures()

    for portrait in engine.featured_portraits(event, character):
        if portrait in pictures:
            return portrait, pictures[portrait]

    return None, None


def show_portrait(send, event, character):
    """
    Put the picture of the character this card features (if an admin
    gave them one) on the message about to be sent, as the big image.
    """

    portrait, picture = portrait_for(event, character)
    url, file = image_attachment(picture, "portrait")

    if not url:
        return send

    embed = send["embed"]
    embed.set_image(url=url)
    info = engine.PORTRAITS[portrait]
    embed.add_field(
        name=f"{info['emoji']} Featuring",
        value=f"**{engine.portrait_name(portrait, character)}**, {info['title']}",
        inline=False,
    )

    if file:
        send["files"] = [f for f in (send.pop("file", None), file) if f]

    return send
