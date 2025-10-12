from rich.progress import Progress, BarColumn, TimeRemainingColumn, TimeElapsedColumn
from datetime import datetime, timedelta
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.live import Live
from rich.text import Text
import pyautogui
import random
import time

console = Console()


class AutoFocusManager:
    def __init__(self, vs_code_shortcut="win+8", browser_shortcut="win+9",
                 vs_code_percent=80, browser_percent=20, total_cycle_minutes=10):
        self.vs_code_shortcut = vs_code_shortcut
        self.browser_shortcut = browser_shortcut
        self.vs_code_percent = vs_code_percent
        self.browser_percent = browser_percent
        self.total_cycle_minutes = total_cycle_minutes
        self.screen_width, self.screen_height = pyautogui.size()
        self._running = True
        
    # --------------------------------------
    # 
    # # Core interaction methods
    # --------------------------------------
    def press_shortcut(self, shortcut):
        try:
            keys = shortcut.split('+')
            pyautogui.hotkey(*keys)
            console.log(
                f"[bold green]Pressed shortcut:[/bold green] {shortcut}")
            time.sleep(2.5)
        except Exception as e:
            console.log(
                f"[bold red]Failed to press shortcut {shortcut}:[/bold red] {e}")

    def random_click(self):
        x = random.randint(100, self.screen_width - 100)
        y = random.randint(100, self.screen_height - 100)
        clicks = random.randint(1, 2)
        interval = random.uniform(0.1, 0.3)
        pyautogui.click(x=x, y=y, clicks=clicks, interval=interval)
        console.log(
            f"[cyan]Clicked[/cyan] at ({x}, {y}) with {clicks} click(s)")

    def random_key_press(self):
        key = random.choice(['home', 'end'])
        pyautogui.press(key)
        console.log(f"[magenta]Pressed key:[/magenta] {key.upper()}")

    def random_scroll(self, app="VS Code"):
        amount = random.randint(300, 900)
        direction = random.choice([-1, 1])
        pyautogui.scroll(amount * direction)
        console.log(
            f"[yellow]{app}:[/yellow] Scrolled {'down' if direction == -1 else 'up'} by {amount} units")
    
    # --------------------------------------
    # # Session runners
    # --------------------------------------
    def run_vs_code_session(self, duration_seconds):
        self.press_shortcut(self.vs_code_shortcut)
        end_time = datetime.now() + timedelta(seconds=duration_seconds)

        with Progress(
            "[progress.description]{task.description}",
            BarColumn(),
            "[progress.percentage]{task.percentage:>3.0f}%",
            TimeElapsedColumn(),
            TimeRemainingColumn(),
            console=console,
            transient=True
        ) as progress:
            task = progress.add_task(
                "[bold cyan]VS Code Session[/bold cyan]", total=duration_seconds)

            while datetime.now() < end_time and self._running:
                self.random_click()
                time.sleep(random.uniform(1, 7))
                self.random_key_press()
                time.sleep(random.uniform(1, 9))
                self.random_scroll("VS Code")
                time.sleep(random.uniform(2, 8))
                progress.update(task, completed=(datetime.now(
                ) - (end_time - timedelta(seconds=duration_seconds))).total_seconds())

    def run_browser_session(self, duration_seconds):
        self.press_shortcut(self.browser_shortcut)
        url = self.pick_random_url()
        if url:
            pyautogui.hotkey("ctrl", "l")
            time.sleep(1.5)
            pyautogui.typewrite(url, interval=0.2)
            pyautogui.press("enter")
            console.log(f"[bold blue]Opened URL:[/bold blue] {url}")
            time.sleep(4)

        end_time = datetime.now() + timedelta(seconds=duration_seconds)

        with Progress(
            "[progress.description]{task.description}",
            BarColumn(),
            "[progress.percentage]{task.percentage:>3.0f}%",
            TimeElapsedColumn(),
            TimeRemainingColumn(),
            console=console,
            transient=True
        ) as progress:
            task = progress.add_task(
                "[bold yellow]Browser Session[/bold yellow]", total=duration_seconds)

            while datetime.now() < end_time and self._running:
                self.random_scroll("Browser")
                time.sleep(random.uniform(2, 10))
                progress.update(task, completed=(datetime.now(
                ) - (end_time - timedelta(seconds=duration_seconds))).total_seconds())

    # --------------------------------------
    # Helper
    # --------------------------------------
    def pick_random_url(self):
        try:
            with open("urls.txt", "r") as f:
                urls = [line.strip() for line in f if line.strip()]
            return random.choice(urls) if urls else None
        except FileNotFoundError:
            console.log("[red]urls.txt not found.[/red]")
            return None

    # --------------------------------------
    # Main runner with Live dashboard
    # --------------------------------------
    def run(self):
        console.print(Panel.fit("[bold green]🚀 Automation Started![/bold green]\nPress [bold red]Ctrl+C[/bold red] to stop.",
                      title="AutoFocus Manager", border_style="green"))
        try:
            while self._running:
                total_seconds = self.total_cycle_minutes * 60
                vs_code_time = int(total_seconds * self.vs_code_percent / 100)
                browser_time = total_seconds - vs_code_time

                table = Table(show_header=True, header_style="bold cyan")
                table.add_column("Session", justify="center")
                table.add_column("Duration (sec)", justify="center")
                table.add_column("Start Time", justify="center")
                table.add_column("End Time", justify="center")

                now = datetime.now()
                table.add_row("VS Code", str(vs_code_time), now.strftime("%H:%M:%S"),
                              (now + timedelta(seconds=vs_code_time)).strftime("%H:%M:%S"))
                table.add_row("Browser", str(browser_time),
                              (now + timedelta(seconds=vs_code_time)
                               ).strftime("%H:%M:%S"),
                              (now + timedelta(seconds=total_seconds)).strftime("%H:%M:%S"))

                console.print(Panel(
                    table, title="[bold green]Current Cycle Summary[/bold green]", border_style="bright_green"))

                self.run_vs_code_session(vs_code_time)
                self.run_browser_session(browser_time)

                console.print(Panel(
                    "[bold magenta]Cycle Completed![/bold magenta] 🔁 Starting next in a moment...", border_style="magenta"))
                time.sleep(random.uniform(5, 10))

        except KeyboardInterrupt:
            console.print(
                "\n[bold red]🛑 Automation stopped by user.[/bold red]")
            self._running = False
        except Exception as e:
            console.print(f"[bold red]Unexpected error:[/bold red] {e}")
            self._running = False


# ---------- RUN THE SCRIPT ----------
if __name__ == "__main__":
    auto = AutoFocusManager(
        vs_code_shortcut="win+8",
        browser_shortcut="win+9",
        vs_code_percent=85,
        browser_percent=15,
        total_cycle_minutes=7
    )
    auto.run()
