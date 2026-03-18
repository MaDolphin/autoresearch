import typer

from data_research.cli.commands.artifacts import app as artifacts_app
from data_research.cli.commands.init import init_command
from data_research.cli.commands.plan import plan_command
from data_research.cli.commands.profile import profile_command
from data_research.cli.commands.run import run_command

app = typer.Typer(help="Data Research Framework CLI")


@app.callback()
def main() -> None:
    """Data Research Framework command group."""


app.command("init")(init_command)
app.command("profile")(profile_command)
app.command("plan")(plan_command)
app.command("run")(run_command)
app.add_typer(artifacts_app, name="artifacts")


if __name__ == "__main__":
    app()
