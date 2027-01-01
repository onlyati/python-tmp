import click


def main() -> None:
    hello()


@click.command("hello")
@click.option("-n", "--name", type=click.STRING, default="nobody")
def hello(name: str) -> None:
    print(f"Hello {name}, from click!")


@click.command("bye")
@click.option("-n", "--name", type=click.STRING, default="nobody")
def bye(name: str) -> None:
    print(f"Bye bye {name}, have a nice day!")
    print("And Merry Christmas!")
