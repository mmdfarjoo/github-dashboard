
from rich.console import Console
from rich.prompt import Prompt
from rich.panel import Panel

from github.api import GitHubAPI
from ui.dashboard import show_dashboard

console = Console()


def main():

    console.print(
        Panel(
            "[bold cyan]GitHub Terminal Dashboard[/bold cyan]\n"
            "[white]Welcome![/white]",
            border_style="cyan"
        )
    )

    username = Prompt.ask(
        "Enter GitHub username",
        default="github"
    ).strip()

    if not username:
        console.print("[red]Username cannot be empty![/red]")
        return

    api = GitHubAPI(username)

    try:

        with console.status(
            "[bold green]Fetching GitHub data..."
        ):

            profile = api.get_profile()
            repositories = api.get_repositories()

        show_dashboard(profile, repositories)

        while True:

            console.print(
                "\n[bold yellow]Options[/bold yellow]"
            )

            console.print(
                "[cyan]1[/cyan] Refresh dashboard"
            )

            console.print(
                "[cyan]2[/cyan] Open GitHub profile"
            )

            console.print(
                "[cyan]3[/cyan] Exit"
            )

            choice = Prompt.ask(
                "Choose an option",
                choices=["1", "2", "3"],
                default="1"
            )

            if choice == "1":

                with console.status(
                    "[green]Refreshing..."
                ):

                    profile = api.get_profile()
                    repositories = api.get_repositories()

                show_dashboard(profile, repositories)

            elif choice == "2":

                import webbrowser

                webbrowser.open(profile["html_url"])

            elif choice == "3":

                console.print(
                    "[bold green]Goodbye![/bold green]"
                )

                break

    except Exception as error:

        console.print(
            f"\n[bold red]Error:[/bold red] {error}"
        )

    finally:
        api.close()


if __name__ == "__main__":
    main()
