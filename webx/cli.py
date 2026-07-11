import typer

from webx.core.application import WebX

app = typer.Typer(
    help="WEBX - Offensive Web Security Platform"
)


@app.command()
def info():

    webx = WebX()

    typer.echo("")
    typer.echo("WEBX Community Edition")
    typer.echo(f"Version : {webx.settings.get('project','version')}")
    typer.echo("")


@app.command()
def scan(target: str):

    webx = WebX()

    webx.logger.success("WEBX Started")

    webx.memory.set("target", target)

    typer.echo("")
    typer.echo(f"Target : {target}")
    typer.echo("Scan engine coming soon...")
    typer.echo("")


@app.command()
def memory():

    webx = WebX()

    typer.echo(webx.memory.all())


if __name__ == "__main__":
    app()