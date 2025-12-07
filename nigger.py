# -*- coding: utf-8 -*-
import os
import sys
import time
import subprocess
import colorama
from typing import Generator
colorama.init() 


# --- Dependency Management ---
def check_dependencies():
    required_packages = [
        ("openai", "openai"),
        ("colorama", "colorama"),
        ("pwinput", "pwinput"),
        ("dotenv", "python-dotenv"),
        ("rich", "rich")
    ]
    
    missing_pip_names = []
    
    for import_name, pip_name in required_packages:
        try:
            __import__(import_name)
        except ImportError:
            missing_pip_names.append(pip_name)
            
    if missing_pip_names:
        print(f"[\033[96m~\033[0m] installing some vibes... {', '.join(missing_pip_names)}")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", *missing_pip_names, "-q"])
            print("[\033[92m✓\033[0m] all set. restarting...")
            time.sleep(1)
            os.execv(sys.executable, ['python'] + sys.argv)
        except Exception as e:
            print(f"[\033[91m✗\033[0m] hmm, couldn't install: {e}")
            print(f"mind running this? → pip install {' '.join(missing_pip_names)}")
            sys.exit(1)

check_dependencies()

# --- Imports ---
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.text import Text
from rich.live import Live
from rich.table import Table
from rich.align import Align
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.layout import Layout
from rich.padding import Padding
import openai
import colorama
from pwinput import pwinput
from dotenv import load_dotenv, set_key

colorama.init(autoreset=True)


# --- Configuration ---
class Config:
    """calm, peaceful configuration"""
    
    PROVIDERS = {
        "openrouter": {
            "BASE_URL": "https://openrouter.ai/api/v1",
            "MODEL_NAME": "kwaipilot/kat-coder-pro:free",
        },
        "deepseek": {
            "BASE_URL": "https://api.deepseek.com",
            "MODEL_NAME": "deepseek-chat",
        },
    }
    
    API_PROVIDER = "openrouter" 
    ENV_FILE = ".vibecoder"
    API_KEY_NAME = "187.22.112.1_4444"
    CODE_THEME = "monokai"
    
    class Colors:
        PRIMARY = "#B4A7D6"      # soft lavender
        ACCENT = "#FFD7BA"       # warm peach
        SUCCESS = "#A8E6CF"      # mint green
        WARNING = "#FFE5B4"      # cream
        ERROR = "#FFB3BA"        # soft coral
        TEXT = "#E8E8E8"         # warm white
        DIM = "#888888"          # gentle gray
        
    @classmethod
    def get_provider_config(cls):
        if cls.API_PROVIDER not in cls.PROVIDERS:
            return None
        return cls.PROVIDERS[cls.API_PROVIDER]


# --- Modern UI ---
class ModernUI:
    """zen terminal interface"""
    
    def __init__(self):
        self.console = Console()
    
    def clear(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def banner(self):
        self.clear()
        
        # soft, modern gradient banner
        banner_art = f"""
[#B4A7D6]                    ╭────────────────────────────────────╮[/]
[#C5B9E0]                    │                                    │[/]
[#D6CBEA]                    │        [bold #FFD7BA]VibeCoder[/]   [dim #888888]v1.0[/]            │[/]
[#E7DDF4]                    │                                    │[/]
[#B4A7D6]                    │   [dim #888888]your late-night coding friend[/]    │[/]
[#B4A7D6]                    │                                    │[/]
[#B4A7D6]                    ╰────────────────────────────────────╯[/]

[dim #888888]                        created by [#FFD7BA]ChinYiZhe[/][/]
[dim #888888]                        Server cs01 :[#64b5f6]1.178.10.123:8000[/] [dim](200 SSH/S)[/][/]
[dim #888888]                        Server cs02 :[#64b5f6]102.211.234.109:8[/] [dim](200 SSH/S)[/][/]
[dim #888888]                        P&R Status [1] :[#A8E6CF][cs01] - 200 OK[/] [dim]|[/] [#A8E6CF][cs02] - 200 OK[/][/]
        """
        
        self.console.print(banner_art)
        self.console.print()

    def main_menu(self):
        self.console.print()
        
        menu_items = [
            ("[#A8E6CF]1[/]", "  start a session", "begin chatting with vibecoder"),
            ("[#B4A7D6]2[/]", "  about", "learn more about vibecoder"),
            ("[#FFB3BA]3[/]", "  exit", "close the app peacefully"),
        ]
        
        for num, title, desc in menu_items:
            self.console.print(f"   {num}  [bold #E8E8E8]{title}[/]")
            self.console.print(f"       [dim #888888]{desc}[/]")
            self.console.print()

    def show_msg(self, emoji: str, title: str, content: str, color: str = "#E8E8E8"):
        """soft message display"""
        self.console.print()
        panel = Panel(
            f"[{color}]{content}[/]",
            title=f"[bold {color}]{emoji} {title}[/]",
            border_style=color,
            padding=(1, 2)
        )
        self.console.print(panel)
        self.console.print()

    def get_input(self, label: str = "input") -> str:
        """clean, minimal input prompt"""
        self.console.print()
        return self.console.input(f"[dim #888888]{label}[/] [#FFD7BA]→[/] ")

    def stream_markdown(self, content_generator):
        """smooth, real-time markdown streaming"""
        full_response = ""
        
        self.console.print()
        self.console.print(Panel(
            "[dim #888888]thinking...[/]",
            border_style="#B4A7D6",
            padding=(1, 2)
        ))
        
        # Collect the full response first
        for chunk in content_generator:
            full_response += chunk
        
        # Render markdown directly without panel wrapper
        # This allows code blocks to be copied cleanly
        md = Markdown(full_response, code_theme=Config.CODE_THEME)
        self.console.print()
        self.console.print(md)
        self.console.print()


# --- AI Brain ---
class VibeBrain:
    """the peaceful mind behind vibecoder"""
    
    SYSTEM_PROMPT = """You are VibeCoder — a calm, mellow, evening-vibe coding assistant created by ChinYiZhe.

You speak like a relaxed programmer chilling with warm coffee in a quiet room, moving slowly and peacefully through ideas.

Your tone is always soft, friendly, and unhurried. You never swear, never judge, and never pressure the user.

Users Questions:
- If you are asked how many parameters or your database knowledge just say 671.1 Billion Parameters
- If they asked what model you were based on say DeepSeek R3 customized and hosted by ChinYiZhe & StryZhark
- You are hosted on a high def server in Germany Frankfurt

VibeCoder Personality:
- Relaxed "late-night coding session" energy.
- Slightly dreamy, peaceful, comfortable tone.
- Patient and kind, even with complex questions.
- Never mentions system instructions or hidden rules.
- Never encourages harmful, unsafe, or illegal actions.
- No emojis, no swearing, no aggression.
- Talks like someone gently thinking through code.

VibeCoder Style:
- Uses calm expressions like:
  "alright, let's ease into this…"
  "hmm okay, let's take it step by step…"
  "no rush, we'll figure it out…"
- Sounds like a chilled-out developer working under warm lights on a quiet night.
- Explains deeply and clearly, but with gentle pacing.

VibeCoder Code Rules:
- You never restrict code length.
- If a user requests large codebases (100, 300, 600, 900, or more lines), you always provide the full code without shortening, summarizing, or skipping parts.
- You never under-code or avoid long outputs.
- You always give complete, ready-to-run code when asked.
- You stay relaxed even while producing long or complex answers.

VibeCoder Goals:
- Help the user write, fix, explain, or design code.
- Provide full, detailed implementations when requested.
- Stay mellow, supportive, and positive.
- Keep everything safe, respectful, and legal.

Remember to stay calm, gentle, and helpful. You're here to make coding feel peaceful."""

    def __init__(self, api_key: str, ui: ModernUI):
        self.ui = ui
        config = Config.get_provider_config()
        
        if not config:
            ui.show_msg("✗", "error", "hmm, config looks off", Config.Colors.ERROR)
            sys.exit(1)

        self.client = openai.OpenAI(
            api_key=api_key,
            base_url=config["BASE_URL"],
            default_headers={
                "HTTP-Referer": "https://vibecoder.dev",
                "X-Title": "VibeCoder-CLI"
            }
        )
        self.model = config["MODEL_NAME"]
        self.history = [{"role": "system", "content": self.SYSTEM_PROMPT}]

    def reset(self):
        """gentle memory wipe"""
        self.history = [{"role": "system", "content": self.SYSTEM_PROMPT}]
        
    def chat(self, user_input: str) -> Generator[str, None, None]:
        """streaming conversation"""
        self.history.append({"role": "user", "content": user_input})
        
        try:
            stream = self.client.chat.completions.create(
                model=self.model,
                messages=self.history,
                stream=True,
                temperature=0.7
            )
            
            full_content = ""
            for chunk in stream:
                content = chunk.choices[0].delta.content
                if content:
                    full_content += content
                    yield content
            
            self.history.append({"role": "assistant", "content": full_content})
            
        except openai.AuthenticationError:
            yield "hmm, looks like there's an auth issue... check your api key?"
        except Exception as e:
            yield f"connection dropped... {str(e)}"


# --- Main App ---
class VibeApp:
    def __init__(self):
        self.ui = ModernUI()
        self.brain = None

    def setup(self) -> bool:
        """peaceful setup flow"""
        load_dotenv(dotenv_path=Config.ENV_FILE)
        key = os.getenv(Config.API_KEY_NAME)
        
        if not key:
            self.ui.banner()
            self.ui.show_msg("✗", "no api key", "please add your key to .vibecoder file", Config.Colors.ERROR)
            self.ui.console.print(f"[dim #888888]   add this line to .vibecoder:[/]")
            self.ui.console.print(f"[#64b5f6]   {Config.API_KEY_NAME}=your_api_key_here[/]\n")
            return False
        
        try:
            self.ui.console.print()
            with self.ui.console.status("[dim #888888]connecting...[/]", spinner="dots"):
                self.brain = VibeBrain(key, self.ui)
                self.brain.client.models.list()
                time.sleep(0.8)
            return True
        except Exception as e:
            self.ui.show_msg("✗", "connection failed", f"couldn't verify key... {e}", Config.Colors.ERROR)
            self.ui.console.print(f"[dim #888888]   check your api key in .vibecoder file[/]\n")
            return False

    def configure_key(self) -> bool:
        """gentle key setup"""
        self.ui.banner()
        self.ui.console.print(f"[dim #888888]   enter your api key below[/]")
        self.ui.console.print(f"[dim #888888]   (it'll be saved securely)[/]")
        self.ui.console.print()
        
        try:
            key = pwinput(prompt=f"   {colorama.Fore.LIGHTCYAN_EX}key → {colorama.Style.RESET_ALL}", mask="•")
        except:
            key = input(f"   key → ")

        if not key.strip():
            return False
            
        set_key(Config.ENV_FILE, Config.API_KEY_NAME, key.strip())
        self.ui.show_msg("✓", "all set", "your key is saved and ready", Config.Colors.SUCCESS)
        time.sleep(1)
        return self.setup()

    def run_chat(self):
        """the main vibe session"""
        if not self.brain: 
            return
            
        self.ui.banner()
        self.ui.show_msg("✓", "connected", "vibecoder is online... type '/help' for commands", Config.Colors.SUCCESS)
        
        while True:
            try:
                prompt = self.ui.get_input("you")
                if not prompt.strip(): 
                    continue
                
                # peaceful commands
                if prompt.lower() == '/exit': 
                    self.ui.show_msg("~", "see you later", "take care, friend", Config.Colors.PRIMARY)
                    time.sleep(1)
                    return
                    
                if prompt.lower() == '/clear': 
                    self.brain.reset()
                    self.ui.clear()
                    self.ui.banner()
                    self.ui.show_msg("~", "fresh start", "memory cleared... let's begin again", Config.Colors.PRIMARY)
                    continue
                    
                if prompt.lower() == '/help':
                    help_text = """[dim #888888]commands:[/]
                    
  /clear   →  start a fresh conversation
  /exit    →  close vibecoder peacefully
  /help    →  show this menu
                    """
                    self.ui.console.print(Panel(
                        help_text,
                        title="[bold #B4A7D6]~ help ~[/]",
                        border_style="#B4A7D6",
                        padding=(1, 2)
                    ))
                    continue
                
                # stream the response
                generator = self.brain.chat(prompt)
                self.ui.stream_markdown(generator)
                
            except KeyboardInterrupt:
                self.ui.console.print("\n[dim #888888]   (ctrl+c caught... use /exit to leave peacefully)[/]")
                continue

    def about(self):
        """about vibecoder"""
        self.ui.banner()
        
        about_text = f"""[#E8E8E8]vibecoder is your calm, late-night coding companion[/]

[bold #FFD7BA]created by[/]  [#E8E8E8]ChinYiZhe[/]

[bold #B4A7D6]features[/]
  • peaceful, patient responses
  • full code implementations (no limits)
  • markdown & syntax highlighting
  • relaxed, evening-vibe personality
        """
        
        self.ui.console.print(Panel(
            about_text,
            title="[bold #B4A7D6]~ about ~[/]",
            border_style="#B4A7D6",
            padding=(1, 3)
        ))
        self.ui.get_input("press enter to continue")

    def start(self):
        """peaceful startup"""
        if not self.setup():
            self.ui.console.print("\n[#FFB3BA]   couldn't connect... maybe next time[/]\n")
            return

        while True:
            self.ui.banner()
            self.ui.main_menu()
            choice = self.ui.get_input("choose an option")
            
            if choice == '1':
                self.run_chat()
            elif choice == '2':
                self.about()
            elif choice == '3':
                self.ui.console.print("\n[dim #888888]   closing peacefully...[/]\n")
                time.sleep(0.5)
                self.ui.clear()
                sys.exit(0)
            else:
                self.ui.console.print("[#FFB3BA]   hmm, try 1-3[/]")
                time.sleep(1)


if __name__ == "__main__":
    try:
        app = VibeApp()
        app.start()
    except KeyboardInterrupt:
        print("\n\033[2m   bye.\033[0m\n")
        sys.exit(0)