class Colors:
    """Paint texts with ANSI colors using the color names of the map."""

    RESET: str = "\033[0m"
    CODES: dict[str, str] = {
        "red": "\033[31m",
        "green": "\033[32m",
        "yellow": "\033[33m",
        "blue": "\033[34m",
        "magenta": "\033[35m",
        "cyan": "\033[36m",
        "white": "\033[37m",
        "gray": "\033[90m",
        "orange": "\033[38;5;208m",
        "pink": "\033[38;5;213m",
        "purple": "\033[38;5;129m",
        "brown": "\033[38;5;94m",
        "lime": "\033[38;5;118m",
    }

    @classmethod
    def paint(cls, text: str, color: str) -> str:
        """Return the text painted with the color.

        If the color is unknown (or 'none'), the text is returned unchanged.
        """

        code: str | None = cls.CODES.get(color.lower())
        if code is None:
            return text
        return f"{code}{text}{cls.RESET}"
