#!/data/data/com.termux/files/usr/bin/env python

"""Create, push and maintain GitHub repositories from the command line.

Typer CLI with create/push/status/config commands. Uses the gh CLI when available and falls back to the REST API with a token from --token or an env file.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path
from typing import Optional

from loguru import logger
from rich.console import Console
from typing import Any, Literal, NoReturn


__version__: str = "1.0.0"

DEFAULT_ENV_FILE = Path.home() / ".env"
DEFAULT_GLOBAL_GITIGNORE = Path.home() / ".gitignore"
DEFAULT_USERNAME: str = "i4147"
DEFAULT_GIT_USER: str = "i4147"
DEFAULT_GIT_EMAIL: str = "yesnacoc@gmail.com"
DEFAULT_BRANCH: str = "main"
DEFAULT_DESCRIPTION: str = "created with python"

LOG_DIR = Path.home() / "tmp" / "apps" / "ghrepo"
LOG_DIR.mkdir(parents=True, exist_ok=True)
logger.remove()
logger.add(
    LOG_DIR / "ghrepo.log",
    rotation="1 MB",
    retention="7 days",
    level="ERROR",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}",
)

console = Console()


def _run(cmd: list[str], cwd: Optional[Path] = None, check: bool = False) -> subprocess.CompletedProcess[str]:

    return subprocess.run(cmd, cwd=str(cwd) if cwd else None, text=True, capture_output=True, check=check)


def _git(args: list[str], cwd: Path, check: bool = False) -> subprocess.CompletedProcess[str]:
    return _run(["git", *args], cwd=cwd, check=check)


def _gh_available() -> bool:

    return shutil.which("gh") is not None


def _gh_authed() -> bool:
    return _gh_available() and _run(["gh", "auth", "status"]).returncode == 0


def _is_git_repo(path: Path) -> bool:
    return (path / ".git").exists()


def _init_repo(path: Path) -> None:
    _git(["init"], path)


def _config_user(path: Path, user: str, email: str) -> None:
    _git(["config", "user.name", user], path)
    _git(["config", "user.email", email], path)


def _stage_all(path: Path) -> None:
    _git(["add", "-A"], path)


def _commit(path: Path, message: str) -> bool:
    if not _git(["status", "--porcelain"], path).stdout.strip():
        return False
    return _git(["commit", "-m", message], path).returncode == 0


def _current_branch(path: Path) -> str:
    return _git(["branch", "--show-current"], path).stdout.strip() or "main"


def _rename_branch(path: Path, new_name: str) -> None:
    _git(["branch", "-M", new_name], path)


def _get_remote(path: Path, name: str) -> Optional[str]:
    r = _git(["remote", "get-url", name], path)
    return r.stdout.strip() if r.returncode == 0 and r.stdout.strip() else None


def _set_or_add_remote(path: Path, name: str, url: str) -> None:
    existing = _get_remote(path, name)
    if existing is None:
        _git(["remote", "add", name, url], path)
    elif existing != url:
        _git(["remote", "set-url", name, url], path)


def _push(path: Path, remote: str, branch: str) -> tuple[bool, str]:
    r = _git(["push", "-u", remote, branch], path)
    return r.returncode == 0, (r.stderr or "") + (r.stdout or "")


def _pull_rebase(path: Path, remote: str, branch: str) -> None:
    _git(["pull", remote, branch, "--rebase"], path)


def _copy_gitignore(cwd: Path, source: Path) -> bool:

    target = cwd / ".gitignore"
    if source.exists() and not target.exists():
        shutil.copy2(source, target)
        return True
    return False


def _ensure_readme(cwd: Path, name: str) -> bool:

    from dh import atomic_write

    if any(p.name not in {".git", ".gitignore"} for p in cwd.iterdir()):
        return False
    readme = cwd / "README.md"
    if readme.exists():
        return False
    atomic_write(
        readme,
        f"# {name}\nRepository initialized on {datetime.now():%Y-%m-%d %H:%M:%S}\n",
    )
    return True


def _load_token_file(env_file: Path) -> Optional[str]:
    if not env_file.exists():
        return None
    for line in env_file.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, val = line.partition("=")
        if key.strip() == "GITHUB_TOKEN":
            return val.strip().strip('"').strip("'")
    return None


class GitHubClient:
    def __init__(self, token: Optional[str], username: str) -> None:
        self.token = token
        self.username = username

    def repo_exists(self, name: str) -> bool:
        if _gh_authed():
            return _run(["gh", "repo", "view", f"{self.username}/{name}"]).returncode == 0
        if self.token:
            status, _ = self._rest("GET", f"/repos/{self.username}/{name}", None)
            return status == 200
        return False

    def create(
        self,
        name: str,
        description: str = "",
        private: bool = False,
        auto_init: bool = False,
    ) -> dict[str, Any]:
        if _gh_authed():
            try:
                return self._create_gh(name, description, private, auto_init)
            except RuntimeError as exc:
                logger.warning(f"gh create failed, falling back to REST: {exc}")
        if self.token:
            return self._create_rest(name, description, private, auto_init)
        msg = "No GitHub auth available: run `gh auth login` or provide GITHUB_TOKEN"
        raise RuntimeError(msg)

    def _create_gh(self, name: str, description: str, private: bool, auto_init: bool) -> dict[str, Any]:
        cmd = [
            "gh",
            "repo",
            "create",
            name,
            "--source",
            ".",
            "--remote",
            "origin",
            "--private" if private else "--public",
        ]
        if description:
            cmd.extend(["--description", description])
        if auto_init:
            cmd.append("--add-readme")
        r = _run(cmd)
        if r.returncode != 0:
            raise RuntimeError(r.stderr.strip() or "gh repo create failed")
        return self._default_payload(name)

    def _create_rest(self, name: str, description: str, private: bool, auto_init: bool) -> dict[str, Any]:
        payload = {
            "name": name,
            "description": description,
            "private": private,
            "auto_init": auto_init,
        }
        status, data = self._rest("POST", "/user/repos", payload)
        if status == 201:
            return data
        if status == 422:
            return self._default_payload(name)
        msg = f"GitHub API {status}: {data.get('message', 'unknown')}"
        raise RuntimeError(msg)

    def _default_payload(self, name: str) -> dict[str, Any]:
        base = f"https://github.com/{self.username}/{name}"
        return {
            "name": name,
            "html_url": base,
            "clone_url": f"{base}.git",
            "ssh_url": f"git@github.com:{self.username}/{name}.git",
        }

    def _rest(self, method: str, path: str, payload: Optional[dict[str, Any]]) -> tuple[int, Any]:

        url = f"https://api.github.com{path}"
        data = json.dumps(payload).encode() if payload else None
        req = urllib.request.Request(url, method=method, data=data)
        req.add_header("Authorization", f"token {self.token}")
        req.add_header("Accept", "application/vnd.github.v3+json")
        if payload:
            req.add_header("Content-Type", "application/json")
        try:
            with urllib.request.urlopen(req) as resp:
                return resp.status, json.loads(resp.read().decode())
        except urllib.error.HTTPError as exc:
            body = exc.read().decode()
            try:
                parsed = json.loads(body)
            except json.JSONDecodeError:
                parsed = {"message": body}
            return exc.code, parsed


def _build_client(token: Optional[str], env_file: Path, username: str) -> GitHubClient:

    resolved = token or os.environ.get("GITHUB_TOKEN") or _load_token_file(env_file)
    return GitHubClient(resolved, username)


def _fail(msg: str, exc: Optional[Exception] = None) -> NoReturn:
    logger.error(f"{msg}: {exc}" if exc is not None else msg)
    console.print(f"[red]✗ {msg}[/red]")
    raise SystemExit(1)


def _main(verbose: bool = False) -> None:
    if verbose:
        logger.add(sys.stderr, level="DEBUG", format="<level>{level}</level> | {message}")


def create(
    name: str,
    description: str = DEFAULT_DESCRIPTION,
    private: bool = False,
    auto_init: bool = False,
    token: Optional[str] = None,
    env_file: Path = DEFAULT_ENV_FILE,
    username: str = DEFAULT_USERNAME,
) -> None:
    from rich.panel import Panel

    client = _build_client(token, env_file, username)
    try:
        data = client.create(name, description, private, auto_init)
    except RuntimeError as exc:
        _fail("Failed to create repository", exc)
    console.print(
        Panel.fit(
            f"[bold]Name:[/bold]  {data['name']}\n"
            f"[bold]URL:[/bold]   {data.get('html_url', '')}\n"
            f"[bold]Clone:[/bold] {data.get('clone_url', data.get('ssh_url', ''))}",
            title="✓ Repository created",
            border_style="green",
        )
    )


def push(
    name: Optional[str] = None,
    branch: str = DEFAULT_BRANCH,
    message: Optional[str] = None,
    remote: str = "origin",
    protocol: Literal["ssh", "https"] = "ssh",
    private: bool = False,
    description: Optional[str] = None,
    existing: Literal["ask", "merge", "new", "exit"] = "merge",
    no_gitignore: bool = False,
    no_readme: bool = False,
    no_commit: bool = False,
    no_push: bool = False,
    pull_rebase: bool = True,
    yes: bool = False,
    token: Optional[str] = None,
    env_file: Path = DEFAULT_ENV_FILE,
    username: str = DEFAULT_USERNAME,
    git_user: str = DEFAULT_GIT_USER,
    git_email: str = DEFAULT_GIT_EMAIL,
    global_gitignore: Path = DEFAULT_GLOBAL_GITIGNORE,
) -> None:

    from rich.panel import Panel

    if not shutil.which("git"):
        _fail("git is not installed")

    cwd = Path.cwd()
    repo_name = name or cwd.name
    msg = message or datetime.now().strftime("Auto-commit: %Y-%m-%d %H:%M:%S")
    client = _build_client(token, env_file, username)

    console.rule(f"[bold]ghrepo push → {repo_name}[/bold]")

    if _is_git_repo(cwd):
        if existing == "exit":
            console.print("[yellow]• Repository exists (--existing=exit)[/yellow]")
            return
        if existing == "new":
            if not name and yes:
                _fail("--existing=new requires --name when --yes is set")
            if not name:
                new_name = input("New repository name").strip()
                if not new_name:
                    _fail("Repository name cannot be empty")
                repo_name = new_name
        elif existing == "ask" and not yes and sys.stdin.isatty():
            console.print("[yellow]• Git repo already exists.[/yellow]")
            choice = input("1=merge  2=new  3=exit", default="1")
            if choice == "3":
                return
            if choice == "2":
                new_name = input("New repository name: ").strip()
                if not new_name:
                    _fail("Repository name cannot be empty")
                repo_name = new_name
        console.print(f"[dim]• Using existing git repo ({repo_name})[/dim]")
    else:
        _init_repo(cwd)
        _config_user(cwd, git_user, git_email)
        console.print("[green]✓ Initialized git repository[/green]")

    if not no_gitignore and _copy_gitignore(cwd, global_gitignore.expanduser()):
        console.print("[green]✓ Copied .gitignore[/green]")

    if not no_readme and _ensure_readme(cwd, repo_name):
        console.print("[green]✓ Created README.md[/green]")

    if not no_commit:
        _stage_all(cwd)
        if _commit(cwd, msg):
            console.print(f"[green]✓ Committed: {msg}[/green]")
        else:
            console.print("[yellow]• Nothing to commit[/yellow]")

    current = _current_branch(cwd)
    if current and current != branch:
        _rename_branch(cwd, branch)
        console.print(f"[green]✓ Renamed branch {current} → {branch}[/green]")

    if no_push:
        console.print("[green]✓ Local-only mode (--no-push)[/green]")
        return

    try:
        if not client.repo_exists(repo_name):
            client.create(repo_name, description or DEFAULT_DESCRIPTION, private, auto_init=False)
            console.print(f"[green]✓ Created GitHub repo {username}/{repo_name}[/green]")
        else:
            console.print(f"[green]✓ Repo exists: {username}/{repo_name}[/green]")
    except RuntimeError as exc:
        _fail("Failed to create GitHub repository", exc)

    url = (
        f"git@github.com:{username}/{repo_name}.git"
        if protocol == "ssh"
        else f"https://github.com/{username}/{repo_name}.git"
    )
    _set_or_add_remote(cwd, remote, url)
    console.print(f"[green]✓ Remote {remote}: {url}[/green]")

    console.print(f"[dim]• Pushing {branch} → {remote}...[/dim]")
    ok, err = _push(cwd, remote, branch)
    if (
        not ok
        and pull_rebase
        and any(
            s in err
            for s in (
                "non-fast-forward",
                "fetch first",
                "rejected",
                "remote contains work",
            )
        )
    ):
        console.print("[yellow]• Pulling with rebase...[/yellow]")
        _pull_rebase(cwd, remote, branch)
        ok, err = _push(cwd, remote, branch)
    if not ok:
        _fail(f"Push failed: {err.strip()[:300]}")

    console.print(
        Panel.fit(
            f"[bold]https://github.com/{username}/{repo_name}[/bold]",
            title="✓ Pushed to GitHub",
            border_style="green",
        )
    )


def status() -> None:
    from rich.table import Table

    cwd = Path.cwd()
    table = Table(title="Repository status")
    table.add_column("Key", style="cyan")
    table.add_column("Value")
    table.add_row("Path", str(cwd))
    if not _is_git_repo(cwd):
        table.add_row("Git", "[red]not initialized[/red]")
        console.print(table)
        return
    table.add_row("Git", "[green]initialized[/green]")
    table.add_row("Branch", _current_branch(cwd))
    table.add_row("Remote origin", _get_remote(cwd, "origin") or "[dim](none)[/dim]")
    dirty = bool(_git(["status", "--porcelain"], cwd).stdout.strip())
    table.add_row("Dirty", "[yellow]yes[/yellow]" if dirty else "[green]no[/green]")
    console.print(table)


def config_cmd(env_file: Path = DEFAULT_ENV_FILE) -> None:

    from rich.table import Table

    git_bin = shutil.which("git")
    gh_bin = shutil.which("gh")
    token = _load_token_file(env_file) or os.environ.get("GITHUB_TOKEN")
    table = Table(title="Configuration")
    table.add_column("Key", style="cyan")
    table.add_column("Value")
    table.add_row("Version", __version__)
    table.add_row("Env file", str(env_file))
    table.add_row("Token", "[green]✓ set[/green]" if token else "[red]✗ missing[/red]")
    table.add_row("gh CLI", f"[green]✓ {gh_bin}[/green]" if gh_bin else "[red]✗ not found[/red]")
    table.add_row("gh authed", "[green]✓[/green]" if _gh_authed() else "[red]✗[/red]")
    table.add_row("git", f"[green]✓ {git_bin}[/green]" if git_bin else "[red]✗ not found[/red]")
    table.add_row("Log file", str(LOG_DIR / "ghrepo.log"))
    console.print(table)


def _add_auth_options(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("-t", "--token", default=None, help="GitHub API token (or GITHUB_TOKEN).")
    parser.add_argument("-e", "--env-file", type=Path, default=DEFAULT_ENV_FILE, help="Env file path.")
    parser.add_argument("-u", "--username", default=DEFAULT_USERNAME, help="GitHub username.")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Create, push and maintain GitHub repositories.")
    parser.add_argument("-V", "--version", action="version", version=f"ghrepo {__version__}")
    parser.add_argument("--verbose", "-v", action="store_true", help="Enable debug logging to stderr.")
    commands = parser.add_subparsers(dest="command", required=True)

    create_parser = commands.add_parser("create", help="Create a GitHub repository.")
    create_parser.add_argument("name", help="Repository name.")
    create_parser.add_argument("-d", "--description", default=DEFAULT_DESCRIPTION, help="Repo description.")
    visibility = create_parser.add_mutually_exclusive_group()
    visibility.add_argument("-p", "--private", dest="private", action="store_true", help="Create a private repository.")
    visibility.add_argument("--public", dest="private", action="store_false", help="Create a public repository.")
    create_parser.set_defaults(private=False)
    create_parser.add_argument("-a", "--auto-init", action="store_true", help="Initialize with README.")
    _add_auth_options(create_parser)

    push_parser = commands.add_parser("push", help="Commit and push the current repository to GitHub.")
    push_parser.add_argument("name", nargs="?", help="Repo name (default: current directory basename).")
    push_parser.add_argument("--branch", "-b", default=DEFAULT_BRANCH, help="Branch name.")
    push_parser.add_argument("-m", "--message", help="Commit message.")
    push_parser.add_argument("-r", "--remote", default="origin", help="Remote name.")
    push_parser.add_argument("-P", "--protocol", choices=("ssh", "https"), default="ssh", help="URL protocol.")
    push_visibility = push_parser.add_mutually_exclusive_group()
    push_visibility.add_argument("-R", "--private", dest="private", action="store_true", help="Create a private repository.")
    push_visibility.add_argument("--public", dest="private", action="store_false", help="Create a public repository.")
    push_parser.set_defaults(private=False)
    push_parser.add_argument("-d", "--description")
    push_parser.add_argument("-E", "--existing", choices=("ask", "merge", "new", "exit"), default="merge")
    push_parser.add_argument("-n", "--no-gitignore", action="store_true", help="Skip copying ~/.gitignore.")
    push_parser.add_argument("-N", "--no-readme", action="store_true", help="Skip auto README creation.")
    push_parser.add_argument("-o", "--no-commit", action="store_true", help="Skip commit step.")
    push_parser.add_argument("-O", "--no-push", action="store_true", help="Local-only: skip remote creation and push.")
    rebase = push_parser.add_mutually_exclusive_group()
    rebase.add_argument("-U", "--pull-rebase", dest="pull_rebase", action="store_true", help="Auto-rebase on push rejection.")
    rebase.add_argument("--no-pull-rebase", dest="pull_rebase", action="store_false")
    push_parser.set_defaults(pull_rebase=True)
    push_parser.add_argument("--yes", "-y", action="store_true", help="Non-interactive mode.")
    _add_auth_options(push_parser)
    push_parser.add_argument("-g", "--git-user", default=DEFAULT_GIT_USER, help="git user.name.")
    push_parser.add_argument("-G", "--git-email", default=DEFAULT_GIT_EMAIL, help="git user.email.")
    push_parser.add_argument("-l", "--global-gitignore", type=Path, default=DEFAULT_GLOBAL_GITIGNORE, help="Path to global .gitignore.")

    commands.add_parser("status", help="Show current repository status.")
    config_parser = commands.add_parser("config", help="Show GitHub and git configuration.")
    config_parser.add_argument("-e", "--env-file", type=Path, default=DEFAULT_ENV_FILE, help="Env file path.")
    return parser


def main(argv: Optional[list[str]] = None) -> int:
    try:
        args = build_parser().parse_args(argv)
        _main(args.verbose)
        if args.command == "create":
            create(**{key: value for key, value in vars(args).items() if key not in {"command", "verbose"}})
        elif args.command == "push":
            push(**{key: value for key, value in vars(args).items() if key not in {"command", "verbose"}})
        elif args.command == "status":
            status()
        elif args.command == "config":
            config_cmd(args.env_file)
        return 0
    except SystemExit:
        raise
    except Exception as exc:
        logger.exception("Unexpected failure")
        console.print(f"[red]✗ Unexpected error: {exc}[/red]")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
