import typer

from hr_autoresearch.cli.commands.init import init_command

app = typer.Typer(help="HR AutoResearch CLI")


@app.callback()
def main() -> None:
    """HR AutoResearch command group."""


app.command("init")(init_command)


if __name__ == "__main__":
    app()
