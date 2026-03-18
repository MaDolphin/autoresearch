import typer

from hr_autoresearch.cli.commands.artifacts import app as artifacts_app
from hr_autoresearch.cli.commands.init import init_command
from hr_autoresearch.cli.commands.plan import plan_command
from hr_autoresearch.cli.commands.profile import profile_command
from hr_autoresearch.cli.commands.run import run_command

app = typer.Typer(help="HR AutoResearch CLI")


@app.callback()
def main() -> None:
    """HR AutoResearch command group."""


app.command("init")(init_command)
app.command("profile")(profile_command)
app.command("plan")(plan_command)
app.command("run")(run_command)
app.add_typer(artifacts_app, name="artifacts")


if __name__ == "__main__":
    app()
