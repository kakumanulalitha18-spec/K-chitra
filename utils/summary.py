from textwrap import shorten


def generate_summary(text):

    if len(text.split()) < 20:
        return text

    return shorten(
        text,
        width=150,
        placeholder="..."
    )