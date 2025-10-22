from pyfiglet import Figlet


class Message:
    char: str = "="
    figlet: Figlet = Figlet(font="Big")

    @classmethod
    def body_str(cls, msg: str | list[str] | dict) -> str:
        """Return msg (body) as a formatted string."""
        if isinstance(msg, str):
            return msg + "\n"
        elif isinstance(msg, list) and all(isinstance(_, str) for _ in msg):
            return "\n".join([s for s in msg]) + "\n"
        elif isinstance(msg, dict):
            return "\n".join([f"{k}: {v}" for k, v in msg.items()]) + "\n"
        else:
            raise TypeError("body must be a str or a list of str.")

    @classmethod
    def head_str(cls, msg: str) -> str:
        """Return msg (head) as a formatted string."""
        top_bottom = cls.char * len(msg)
        return top_bottom + "\n" + msg + "\n" + top_bottom + "\n"

    @classmethod
    def header_str(cls, msg: str) -> str:
        """Return msg (header) as a FigletString."""
        return cls.figlet.renderText(msg)

    @classmethod
    def render(
        cls,
        header: str | None = None,
        head: str | None = None,
        body: str | list[str] | dict | None = None,
    ):
        """Render header, head, body."""
        if header is None and head is None and body is None:
            raise ValueError("At least one argument should have a value.")

        if header is not None:
            print(cls.header_str(header), end="")

        if head is not None:
            print(cls.head_str(head), end="")

        if body is not None:
            print(cls.body_str(body), end="")
