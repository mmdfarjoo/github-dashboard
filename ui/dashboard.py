
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.columns import Columns
from rich.text import Text
from rich import box

console = Console()


def show_header():

    console.print(
        Panel(
            "[bold white]GITHUB TERMINAL DASHBOARD[/bold white]\n"
            "[cyan]Your GitHub profile from Linux terminal[/cyan]",
            border_style="bright_blue",
            box=box.DOUBLE
        )
    )


def show_profile(profile):

    name = profile.get("name") or "Not specified"
    bio = profile.get("bio") or "No bio available"
    location = profile.get("location") or "Unknown"
    blog = profile.get("blog") or "Not specified"

    info = (
        f"[bold cyan]Username:[/bold cyan] "
        f"@{profile.get('login')}\n"
        f"[bold cyan]Name:[/bold cyan] {name}\n"
        f"[bold cyan]Bio:[/bold cyan] {bio}\n"
        f"[bold cyan]Location:[/bold cyan] {location}\n"
        f"[bold cyan]Website:[/bold cyan] {blog}\n"
        f"[bold cyan]Joined:[/bold cyan] "
        f"{profile.get('created_at', '')[:10]}\n"
    )

    console.print(
        Panel(
            info,
            title="[bold green]Profile Information[/bold green]",
            border_style="green"
        )
    )


def show_statistics(profile):

    table = Table(
        title="GitHub Statistics",
        box=box.ROUNDED,
        border_style="cyan"
    )

    table.add_column("Metric", style="bold cyan")
    table.add_column("Value", justify="right", style="bold white")

    table.add_row("Repositories", str(profile.get("public_repos", 0)))
    table.add_row("Followers", str(profile.get("followers", 0)))
    table.add_row("Following", str(profile.get("following", 0)))
    table.add_row("Public Gists", str(profile.get("public_gists", 0)))

    console.print(table)


def show_repositories(repositories):

    table = Table(
        title="Latest Repositories",
        box=box.ROUNDED,
        border_style="blue"
    )

    table.add_column("Repository", style="bold cyan")
    table.add_column("Language", style="yellow")
    table.add_column("Stars", justify="right")
    table.add_column("Forks", justify="right")
    table.add_column("Updated", style="green")

    for repo in repositories[:5]:

        table.add_row(
            repo.get("name", ""),
            repo.get("language") or "Unknown",
            str(repo.get("stargazers_count", 0)),
            str(repo.get("forks_count", 0)),
            repo.get("updated_at", "")[:10]
        )

    console.print(table)


def show_languages(repositories):

    languages = {}

    for repo in repositories:

        language = repo.get("language")

        if language:
            languages[language] = (
                languages.get(language, 0) + 1
            )

    if not languages:

        console.print("[yellow]No language data found.[/yellow]")
        return

    total = sum(languages.values())

    table = Table(
        title="Languages",
        box=box.SIMPLE,
        border_style="magenta"
    )

    table.add_column("Language")
    table.add_column("Repositories")
    table.add_column("Percentage")
    table.add_column("Distribution")

    for language, count in sorted(
        languages.items(),
        key=lambda item: item[1],
        reverse=True
    ):

        percentage = count / total * 100

        bar = "█" * round(percentage / 5)

        table.add_row(
            language,
            str(count),
            f"{percentage:.1f}%",
            f"[cyan]{bar}[/cyan]"
        )

    console.print(table)


def show_footer(profile):

    console.print(
        Panel(
            f"[bold cyan]{profile.get('html_url', '')}[/bold cyan]\n"
            "[dim]Powered by Python, Rich and GitHub REST API[/dim]",
            border_style="bright_blue"
        )
    )


def show_dashboard(profile, repositories):

    console.clear()

    show_header()
    show_profile(profile)
    show_statistics(profile)

    console.print()
    show_repositories(repositories)

    console.print()
    show_languages(repositories)

    console.print()
    show_footer(profile)
