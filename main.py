import click

@click.group()
def cli():
    """
    A handy CLI tool
    """
    pass


@cli.command()
@click.option('--name', prompt='Your Name', help='The name of the user.')
def greet(name:str):
    """
    Simple program which greets the user
    """
    click.echo(f"Hello, {name}! Welcome to the world of CLI tools in Python.")

@cli.command()
@click.argument('numbers', nargs=-1, type=int)
def add(numbers):
    """
    Simple program which greets the user
    """
    result = sum(numbers)
    click.echo(f"The sum is: {result}")


if __name__ == '__main__':
    cli()
