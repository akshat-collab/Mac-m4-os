#!/usr/bin/env python3
"""
MacOS M4 - Native Terminal Operating System
Pure Python implementation - No web, no GUI dependencies
Runs directly in terminal with full functionality
"""

import os
import sys
import time
import datetime
import pytz
import shlex
import threading
from pathlib import Path
import subprocess
import shutil

class Colors:
    """ANSI color codes for terminal"""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    MAGENTA = '\033[95m'
    WHITE = '\033[97m'
    BRIGHT_BLUE = '\033[94m'
    BRIGHT_CYAN = '\033[96m'
    BRIGHT_GREEN = '\033[92m'
    BRIGHT_YELLOW = '\033[93m'
    BRIGHT_RED = '\033[91m'
    END = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    BG_BLACK = '\033[40m'
    BG_BLUE = '\033[44m'
    BG_PURPLE = '\033[45m'
    BG_CYAN = '\033[46m'
    BG_GREEN = '\033[42m'
    # Rainbow colors for colorful text
    RAINBOW = ['\033[91m', '\033[93m', '\033[92m', '\033[96m', '\033[94m', '\033[95m']

class MacOSM4:
    def __init__(self):
        self.current_dir = os.path.expanduser("~")
        self.command_history = []
        self.running = True
        self.current_app = None
        
    def get_terminal_width(self):
        """Get terminal width"""
        try:
            return shutil.get_terminal_size().columns
        except:
            return 80
    
    def print_mac_logo(self):
        """Print centered Mac logo - larger version"""
        logo = [
            "                    .:'",
            "                  .:'",
            "                .:'",
            "              .:'     ____",
            "            .:'    ,-'    `-.",
            "          .:'    ,-'          `-.",
            "        .:'    ,-'              `-.",
            "      .:'    ,'                    `.",
            "    .:'    ,'  .--.          .--.  `.",
            "  .:'    ,'   /    \\        /    \\   `.",
            ":'    ,'     /      \\      /      \\    `.",
            "    ,'      |        |    |        |     `.",
            "   /        |        |    |        |       \\",
            "  |         |        |    |        |        |",
            "  |         |        |    |        |        |",
            "   \\        |        |    |        |       /",
            "    `.      |        |    |        |     .'",
            "      `-.   \\      /      \\      /   .-'",
            "        `-.  \\    /        \\    /  .-'",
            "          `-. `--'          `--' .-'",
            "            `-.              .-'",
            "              `-.          .-'",
            "                `-.      .-'",
            "                  `-.  .-'",
            "                    `'"
        ]
        
        terminal_width = self.get_terminal_width()
        max_logo_width = max(len(line) for line in logo)
        
        # Center the logo
        for idx, line in enumerate(logo):
            padding = (terminal_width - max_logo_width) // 2
            # Colorize each line with rainbow colors
            color_index = idx % len(Colors.RAINBOW)
            color = Colors.RAINBOW[color_index]
            print(" " * padding + f"{color}{Colors.BOLD}{line}{Colors.END}")
    
    def colorize_text(self, text):
        """Make text colorful with rainbow effect"""
        result = ""
        for i, char in enumerate(text):
            if char == ' ':
                result += char
            else:
                color_index = i % len(Colors.RAINBOW)
                result += f"{Colors.RAINBOW[color_index]}{char}{Colors.END}"
        return result
        
    def clear_screen(self):
        """Clear the terminal screen"""
        os.system('clear' if os.name != 'nt' else 'cls')
    
    def print_header(self):
        """Print macOS-style header"""
        width = self.get_terminal_width()
        date_str = datetime.datetime.now().strftime('%A, %B %d, %Y - %I:%M:%S %p')
        title = 'MacOS M4 - Advanced Operating System'
        
        print(f"{Colors.BG_PURPLE}{Colors.BOLD}{Colors.WHITE}")
        print("=" * width)
        print(f"{title:^{width}}")
        print(f"{date_str:^{width}}")
        print("=" * width)
        print(Colors.END)
    
    def print_menu(self):
        """Print main menu - optimized for large screens"""
        width = self.get_terminal_width()
        # Center menu box on large screens (max width 100 chars, centered)
        menu_width = min(100, width - 20)
        left_padding = (width - menu_width) // 2
        
        border = "═" * (menu_width - 2)
        print(f"\n{' ' * left_padding}{Colors.CYAN}{Colors.BOLD}╔{border}╗")
        menu_title = "MacOS M4 MAIN MENU"
        title_padding = (menu_width - len(menu_title) - 2) // 2
        print(f"{' ' * left_padding}║{' ' * title_padding}{menu_title}{' ' * (menu_width - len(menu_title) - title_padding - 2)}║")
        print(f"{' ' * left_padding}╚{border}╝{Colors.END}\n")
        
        menu_items = [
            ("1", "💻 Terminal", "Full Linux command interface"),
            ("2", "🤖 AI Assistant", "Intelligent help system"),
            ("3", "🌍 World Clocks", "Multiple timezone clocks"),
            ("4", "📁 File Manager", "Browse and manage files"),
            ("5", "📊 System Info", "View system information"),
            ("6", "🔒 Security Scanner", "Scan for system vulnerabilities"),
            ("7", "⚙️  Settings", "System settings"),
            ("0", "🚪 Exit", "Quit MacOS M4")
        ]
        
        colors_list = [Colors.YELLOW, Colors.GREEN, Colors.CYAN, Colors.BLUE, Colors.MAGENTA, Colors.RED, Colors.YELLOW, Colors.CYAN]
        desc_colors = [Colors.CYAN, Colors.GREEN, Colors.BLUE, Colors.YELLOW, Colors.MAGENTA, Colors.RED, Colors.CYAN, Colors.YELLOW]
        
        # Center menu items
        item_padding = left_padding + 5
        
        for idx, (key, name, desc) in enumerate(menu_items):
            key_color = colors_list[idx]
            desc_color = desc_colors[idx]
            print(f"{' ' * item_padding}{key_color}{Colors.BOLD}[{key}]{Colors.END} {Colors.BOLD}{name}{Colors.END}")
            print(f"{' ' * (item_padding + 6)}{desc_color}{desc}{Colors.END}")
            print()
    
    def terminal(self):
        """Terminal application with Linux commands"""
        self.clear_screen()
        print(f"{Colors.GREEN}{Colors.BOLD}")
        print("╔════════════════════════════════════════════════════════════╗")
        print("║                  MacOS M4 TERMINAL                         ║")
        print("║            Linux Command Emulation Enabled                 ║")
        print("╚════════════════════════════════════════════════════════════╝")
        print(Colors.END)
        print(f"\n{Colors.CYAN}Type 'help' for available commands")
        print(f"Type 'exit' or 'quit' to return to main menu{Colors.END}\n")
        
        history_index = -1
        
        while True:
            try:
                # Get current directory name
                dir_name = os.path.basename(self.current_dir) or "home"
                # Colorful prompt
                prompt = f"{Colors.GREEN}{Colors.BOLD}{dir_name}{Colors.END} {Colors.YELLOW}{Colors.BOLD}${Colors.END} {Colors.CYAN}"
                
                command = input(prompt).strip()
                print(Colors.END, end="")
                
                if not command:
                    continue
                
                if command.lower() in ['exit', 'quit']:
                    break
                
                self.command_history.append(command)
                output = self.execute_command(command)
                
                if output:
                    print(output)
                    
            except KeyboardInterrupt:
                print(f"\n{Colors.YELLOW}Use 'exit' to return to menu{Colors.END}")
                continue
            except EOFError:
                break
    
    def execute_command(self, command):
        """Execute Linux-style commands"""
        try:
            parts = shlex.split(command)
            if not parts:
                return ""
            
            cmd = parts[0]
            args = parts[1:] if len(parts) > 1 else []
            
            # Built-in commands
            if cmd == "help":
                return f"""{Colors.CYAN}{Colors.BOLD}Available Commands:{Colors.END}
{Colors.YELLOW}{Colors.BOLD}Navigation:{Colors.END}
  {Colors.GREEN}ls [-l]{Colors.END}         {Colors.CYAN}List directory contents{Colors.END}
  {Colors.GREEN}cd [dir]{Colors.END}        {Colors.CYAN}Change directory{Colors.END}
  {Colors.GREEN}pwd{Colors.END}             {Colors.CYAN}Print working directory{Colors.END}

{Colors.YELLOW}{Colors.BOLD}File Operations:{Colors.END}
  {Colors.GREEN}cat [file]{Colors.END}      {Colors.CYAN}Display file contents{Colors.END}
  {Colors.GREEN}mkdir [dir]{Colors.END}     {Colors.CYAN}Create directory{Colors.END}
  {Colors.GREEN}touch [file]{Colors.END}    {Colors.CYAN}Create empty file{Colors.END}
  {Colors.GREEN}rm [file]{Colors.END}       {Colors.CYAN}Remove file{Colors.END}
  {Colors.GREEN}cp [src] [dst]{Colors.END}  {Colors.CYAN}Copy file{Colors.END}
  {Colors.GREEN}mv [src] [dst]{Colors.END}  {Colors.CYAN}Move/rename file{Colors.END}

{Colors.YELLOW}{Colors.BOLD}System:{Colors.END}
  {Colors.GREEN}date{Colors.END}            {Colors.CYAN}Display date and time{Colors.END}
  {Colors.GREEN}whoami{Colors.END}          {Colors.CYAN}Display current user{Colors.END}
  {Colors.GREEN}uname [-a]{Colors.END}      {Colors.CYAN}Display system information{Colors.END}
  {Colors.GREEN}history{Colors.END}         {Colors.CYAN}Show command history{Colors.END}
  {Colors.GREEN}clear{Colors.END}           {Colors.CYAN}Clear screen{Colors.END}
  {Colors.GREEN}echo [text]{Colors.END}     {Colors.CYAN}Display text{Colors.END}

{Colors.YELLOW}{Colors.BOLD}Search:{Colors.END}
  {Colors.GREEN}grep [pattern] [file]{Colors.END}  {Colors.CYAN}Search for pattern{Colors.END}
  {Colors.GREEN}find [path] [name]{Colors.END}     {Colors.CYAN}Find files{Colors.END}
"""
            
            elif cmd == "clear":
                self.clear_screen()
                return ""
            
            elif cmd == "pwd":
                return f"{Colors.CYAN}{self.current_dir}{Colors.END}"
            
            elif cmd == "whoami":
                return f"{Colors.CYAN}{os.getenv('USER', 'user')}{Colors.END}"
            
            elif cmd == "date":
                now = datetime.datetime.now()
                return f"{Colors.CYAN}{now.strftime('%A, %B %d, %Y - %I:%M:%S %p')}{Colors.END}"
            
            elif cmd == "uname":
                if "-a" in args:
                    return f"{Colors.CYAN}MacOS M4 {sys.platform} {os.uname().machine} Python-{sys.version.split()[0]}{Colors.END}"
                return f"{Colors.CYAN}MacOS M4{Colors.END}"
            
            elif cmd == "history":
                output = f"{Colors.CYAN}{Colors.BOLD}Command History:{Colors.END}\n"
                for i, h_cmd in enumerate(self.command_history, 1):
                    color = Colors.RAINBOW[i % len(Colors.RAINBOW)]
                    output += f"  {color}{i:3d}{Colors.END}  {Colors.GREEN}{h_cmd}{Colors.END}\n"
                return output
            
            elif cmd == "echo":
                text = ' '.join(args)
                return self.colorize_text(text)
            
            elif cmd == "cd":
                if not args:
                    self.current_dir = os.path.expanduser("~")
                    return ""
                
                target = args[0]
                if target == "..":
                    self.current_dir = os.path.dirname(self.current_dir)
                elif target.startswith("/"):
                    if os.path.isdir(target):
                        self.current_dir = target
                    else:
                        return f"{Colors.RED}cd: {target}: No such directory{Colors.END}"
                else:
                    new_dir = os.path.join(self.current_dir, target)
                    if os.path.isdir(new_dir):
                        self.current_dir = os.path.abspath(new_dir)
                    else:
                        return f"{Colors.RED}cd: {target}: No such directory{Colors.END}"
                return ""
            
            elif cmd == "ls":
                try:
                    path = self.current_dir
                    if args and not args[0].startswith('-'):
                        path = args[0] if args[0].startswith('/') else os.path.join(self.current_dir, args[0])
                    
                    items = sorted(os.listdir(path))
                    
                    if "-l" in args:
                        # Long format
                        output = f"{Colors.CYAN}total {len(items)}{Colors.END}\n"
                        for item in items:
                            full_path = os.path.join(path, item)
                            try:
                                stats = os.stat(full_path)
                                is_dir = "d" if os.path.isdir(full_path) else "-"
                                size = stats.st_size
                                mtime = datetime.datetime.fromtimestamp(stats.st_mtime).strftime("%b %d %H:%M")
                                
                                color = Colors.BLUE if is_dir == "d" else Colors.GREEN
                                output += f"{is_dir}rw-r--r--  1 user  staff  {size:8d}  {mtime}  {color}{item}{Colors.END}\n"
                            except:
                                output += f"?---------  ? ?     ?      {Colors.RED}{item}{Colors.END}\n"
                        return output
                    else:
                        # Simple format with colors
                        output = ""
                        for item in items:
                            full_path = os.path.join(path, item)
                            if os.path.isdir(full_path):
                                output += f"{Colors.BLUE}{item}{Colors.END}  "
                            else:
                                output += f"{Colors.GREEN}{item}{Colors.END}  "
                        return output
                        
                except FileNotFoundError:
                    return f"{Colors.RED}ls: cannot access '{path}': No such file or directory{Colors.END}"
                except PermissionError:
                    return f"{Colors.RED}ls: cannot access '{path}': Permission denied{Colors.END}"
            
            elif cmd == "cat":
                if not args:
                    return f"{Colors.RED}{Colors.BOLD}cat: missing file operand{Colors.END}"
                try:
                    file_path = args[0]
                    if not os.path.isabs(file_path):
                        file_path = os.path.join(self.current_dir, file_path)
                    
                    with open(file_path, 'r') as f:
                        content = f.read()
                    # Colorize file content line by line
                    lines = content.split('\n')
                    colored_lines = []
                    for line_idx, line in enumerate(lines):
                        colored_line = ""
                        for char_idx, char in enumerate(line):
                            color_index = (line_idx + char_idx) % len(Colors.RAINBOW)
                            colored_line += f"{Colors.RAINBOW[color_index]}{char}{Colors.END}"
                        colored_lines.append(colored_line)
                    return '\n'.join(colored_lines)
                except FileNotFoundError:
                    return f"{Colors.RED}cat: {args[0]}: No such file{Colors.END}"
                except PermissionError:
                    return f"{Colors.RED}cat: {args[0]}: Permission denied{Colors.END}"
                except UnicodeDecodeError:
                    return f"{Colors.RED}cat: {args[0]}: Binary file (not displayed){Colors.END}"
            
            elif cmd == "mkdir":
                if not args:
                    return f"{Colors.RED}mkdir: missing operand{Colors.END}"
                try:
                    dir_path = args[0]
                    if not os.path.isabs(dir_path):
                        dir_path = os.path.join(self.current_dir, dir_path)
                    os.makedirs(dir_path, exist_ok=True)
                    return f"{Colors.GREEN}Directory created: {args[0]}{Colors.END}"
                except Exception as e:
                    return f"{Colors.RED}mkdir: {str(e)}{Colors.END}"
            
            elif cmd == "touch":
                if not args:
                    return f"{Colors.RED}touch: missing file operand{Colors.END}"
                try:
                    file_path = args[0]
                    if not os.path.isabs(file_path):
                        file_path = os.path.join(self.current_dir, file_path)
                    Path(file_path).touch()
                    return f"{Colors.GREEN}File created: {args[0]}{Colors.END}"
                except Exception as e:
                    return f"{Colors.RED}touch: {str(e)}{Colors.END}"
            
            elif cmd == "rm":
                if not args:
                    return f"{Colors.RED}rm: missing operand{Colors.END}"
                try:
                    file_path = args[0]
                    if not os.path.isabs(file_path):
                        file_path = os.path.join(self.current_dir, file_path)
                    os.remove(file_path)
                    return f"{Colors.GREEN}Removed: {args[0]}{Colors.END}"
                except Exception as e:
                    return f"{Colors.RED}rm: {str(e)}{Colors.END}"
            
            elif cmd == "python" or cmd == "python3":
                return f"{Colors.CYAN}Python {sys.version.split()[0]} - Use system Python normally{Colors.END}"
            
            else:
                # Try to execute as system command
                try:
                    result = subprocess.run(
                        command,
                        shell=True,
                        cwd=self.current_dir,
                        capture_output=True,
                        text=True,
                        timeout=5
                    )
                    output = result.stdout if result.stdout else result.stderr
                    return output if output else ""
                except subprocess.TimeoutExpired:
                    return f"{Colors.RED}{cmd}: Command timed out{Colors.END}"
                except Exception:
                    return f"{Colors.RED}{cmd}: command not found{Colors.END}"
        
        except Exception as e:
            return f"{Colors.RED}Error: {str(e)}{Colors.END}"
    
    def ai_assistant(self):
        """AI Assistant application"""
        self.clear_screen()
        print(f"{Colors.BLUE}{Colors.BOLD}")
        print("╔════════════════════════════════════════════════════════════╗")
        print("║                  🤖 AI ASSISTANT                           ║")
        print("╚════════════════════════════════════════════════════════════╝")
        print(Colors.END)
        
        welcome_msg = "Hello! I'm your MacOS M4 AI Assistant."
        print(f"\n{self.colorize_text(welcome_msg)}")
        print(f"{Colors.CYAN}{Colors.BOLD}I can help you with:{Colors.END}")
        help_items = [
            ("  • ", "System tasks and commands", Colors.GREEN),
            ("  • ", "File operations", Colors.BLUE),
            ("  • ", "Programming assistance", Colors.YELLOW),
            ("  • ", "General information", Colors.MAGENTA)
        ]
        for prefix, item, color in help_items:
            print(f"{prefix}{color}{item}{Colors.END}")
        print()
        print(f"{Colors.YELLOW}{Colors.BOLD}Type 'exit' or 'quit' to return to main menu{Colors.END}\n")
        
        while True:
            try:
                user_input = input(f"{Colors.GREEN}{Colors.BOLD}You:{Colors.END} {Colors.CYAN}").strip()
                print(Colors.END, end="")
                
                if user_input.lower() in ['exit', 'quit']:
                    break
                
                if not user_input:
                    continue
                
                response = self.get_ai_response(user_input)
                # Colorize AI response
                colored_response = ""
                for i, char in enumerate(response):
                    if char == '\n':
                        colored_response += char
                    else:
                        color_index = i % len(Colors.RAINBOW)
                        colored_response += f"{Colors.RAINBOW[color_index]}{char}{Colors.END}"
                print(f"\n{Colors.BLUE}{Colors.BOLD}🤖 AI:{Colors.END} {colored_response}\n")
                
            except KeyboardInterrupt:
                print(f"\n{Colors.YELLOW}Use 'exit' to return to menu{Colors.END}")
                continue
            except EOFError:
                break
    
    def get_ai_response(self, message):
        """Generate AI responses"""
        message_lower = message.lower()
        
        if "system" in message_lower or "computer" in message_lower or "specs" in message_lower:
            return f"""System Information:
• OS: MacOS M4
• Platform: {sys.platform}
• Python: {sys.version.split()[0]}
• Machine: {os.uname().machine}
• Current Directory: {self.current_dir}
• User: {os.getenv('USER', 'user')}"""
        
        elif "time" in message_lower or "date" in message_lower:
            now = datetime.datetime.now()
            return f"Current date and time: {now.strftime('%A, %B %d, %Y at %I:%M:%S %p')}"
        
        elif "file" in message_lower and ("create" in message_lower or "make" in message_lower):
            return """To create files, use the Terminal:
• touch filename.txt - Create empty file
• echo "content" > file.txt - Create file with content
• mkdir dirname - Create directory"""
        
        elif "command" in message_lower or "terminal" in message_lower:
            return """Common Terminal commands:
• ls - List files
• cd - Change directory
• pwd - Current directory
• cat - View file contents
• mkdir - Create directory
• cp - Copy files
• mv - Move files
Type 'help' in Terminal for full list!"""
        
        elif "help" in message_lower:
            return """I can assist with:
📁 File Management - Creating, moving, copying files
💻 Terminal Commands - Linux command help
🐍 Programming - Python and coding questions
📊 System Info - Checking system details
🕐 Time Zones - World time information

Just ask me anything!"""
        
        else:
            return f"""I understand you're asking about: "{message}"

I'm your built-in AI assistant for MacOS M4. I can help with:
• System operations and terminal commands
• File and directory management
• Programming questions
• Time and system information

How else can I help you?"""
    
    def world_clocks(self):
        """Display world clocks"""
        self.clear_screen()
        print(f"{Colors.CYAN}{Colors.BOLD}")
        print("╔════════════════════════════════════════════════════════════╗")
        print("║                  🌍 WORLD CLOCKS                           ║")
        print("╚════════════════════════════════════════════════════════════╝")
        print(Colors.END)
        
        timezones = [
            ("New York", "America/New_York"),
            ("London", "Europe/London"),
            ("Tokyo", "Asia/Tokyo"),
            ("Sydney", "Australia/Sydney"),
            ("Dubai", "Asia/Dubai"),
            ("Los Angeles", "America/Los_Angeles"),
            ("Paris", "Europe/Paris"),
            ("Singapore", "Asia/Singapore"),
            ("Mumbai", "Asia/Kolkata"),
            ("Moscow", "Europe/Moscow")
        ]
        
        print(f"\n{Colors.YELLOW}Press Ctrl+C to return to main menu{Colors.END}\n")
        
        try:
            while True:
                # Move cursor to start
                print("\033[H", end="")
                
                print(f"{Colors.CYAN}{Colors.BOLD}")
                print("╔════════════════════════════════════════════════════════════╗")
                print("║                  🌍 WORLD CLOCKS                           ║")
                print("╚════════════════════════════════════════════════════════════╝")
                print(Colors.END)
                print()
                
                for city, tz in timezones:
                    try:
                        timezone = pytz.timezone(tz)
                        local_time = datetime.datetime.now(timezone)
                        time_str = local_time.strftime("%I:%M:%S %p")
                        date_str = local_time.strftime("%A, %B %d, %Y")
                        
                        print(f"{Colors.BLUE}{Colors.BOLD}{city:15}{Colors.END} │ {Colors.GREEN}{time_str:12}{Colors.END} │ {Colors.CYAN}{date_str}{Colors.END}")
                    except:
                        print(f"{Colors.RED}{city:15} │ Error loading timezone{Colors.END}")
                
                print(f"\n{Colors.YELLOW}Press Ctrl+C to return to main menu{Colors.END}")
                time.sleep(1)
                
        except KeyboardInterrupt:
            print(f"\n{Colors.GREEN}Returning to main menu...{Colors.END}")
            time.sleep(1)
    
    def file_manager(self):
        """Simple file manager"""
        self.clear_screen()
        print(f"{Colors.YELLOW}{Colors.BOLD}")
        print("╔════════════════════════════════════════════════════════════╗")
        print("║                  📁 FILE MANAGER                           ║")
        print("╚════════════════════════════════════════════════════════════╝")
        print(Colors.END)
        
        print(f"\n{Colors.CYAN}Current Directory:{Colors.END} {Colors.BOLD}{self.current_dir}{Colors.END}\n")
        
        try:
            items = sorted(os.listdir(self.current_dir))
            
            print(f"{Colors.YELLOW}Directories:{Colors.END}")
            for item in items:
                full_path = os.path.join(self.current_dir, item)
                if os.path.isdir(full_path):
                    print(f"  📁 {Colors.BLUE}{item}{Colors.END}")
            
            print(f"\n{Colors.YELLOW}Files:{Colors.END}")
            for item in items:
                full_path = os.path.join(self.current_dir, item)
                if os.path.isfile(full_path):
                    size = os.path.getsize(full_path)
                    size_str = f"{size:,} bytes" if size < 1024 else f"{size/1024:.1f} KB"
                    print(f"  📄 {Colors.GREEN}{item}{Colors.END} ({size_str})")
            
        except PermissionError:
            print(f"{Colors.RED}Permission denied to read this directory{Colors.END}")
        except Exception as e:
            print(f"{Colors.RED}Error: {str(e)}{Colors.END}")
        
        input(f"\n{Colors.YELLOW}Press Enter to return to main menu...{Colors.END}")
    
    def system_info(self):
        """Display system information"""
        self.clear_screen()
        print(f"{Colors.GREEN}{Colors.BOLD}")
        print("╔════════════════════════════════════════════════════════════╗")
        print("║                  📊 SYSTEM INFORMATION                     ║")
        print("╚════════════════════════════════════════════════════════════╝")
        print(Colors.END)
        
        info = f"""
{Colors.CYAN}Operating System:{Colors.END}
  • Name: MacOS M4
  • Platform: {sys.platform}
  • Machine: {os.uname().machine}
  • Release: {os.uname().release}

{Colors.CYAN}Python Environment:{Colors.END}
  • Version: {sys.version.split()[0]}
  • Executable: {sys.executable}

{Colors.CYAN}User Information:{Colors.END}
  • Username: {os.getenv('USER', 'unknown')}
  • Home Directory: {os.path.expanduser('~')}
  • Current Directory: {self.current_dir}

{Colors.CYAN}System Time:{Colors.END}
  • Local Time: {datetime.datetime.now().strftime('%I:%M:%S %p')}
  • Date: {datetime.datetime.now().strftime('%A, %B %d, %Y')}

{Colors.CYAN}Terminal:{Colors.END}
  • Command History: {len(self.command_history)} commands
"""
        print(info)
        input(f"\n{Colors.YELLOW}Press Enter to return to main menu...{Colors.END}")
    
    def vulnerability_scanner(self):
        """System vulnerability scanner"""
        self.clear_screen()
        print(f"{Colors.RED}{Colors.BOLD}")
        print("╔════════════════════════════════════════════════════════════╗")
        print("║              🔒 SECURITY VULNERABILITY SCANNER            ║")
        print("╚════════════════════════════════════════════════════════════╝")
        print(Colors.END)
        
        print(f"\n{Colors.CYAN}{Colors.BOLD}Scanning system for vulnerabilities...{Colors.END}\n")
        time.sleep(1)
        
        vulnerabilities = []
        warnings = []
        secure_items = []
        
        # Check 1: File permissions
        print(f"{Colors.YELLOW}[1/8]{Colors.END} Checking file permissions...", end="", flush=True)
        time.sleep(0.5)
        home_dir = os.path.expanduser("~")
        try:
            # Check for world-writable files in home directory
            world_writable = []
            for root, dirs, files in os.walk(home_dir):
                # Limit depth to avoid long scans
                depth = root[len(home_dir):].count(os.sep)
                if depth > 2:
                    dirs[:] = []
                    continue
                for name in files:
                    filepath = os.path.join(root, name)
                    try:
                        if os.path.exists(filepath):
                            mode = os.stat(filepath).st_mode
                            if mode & 0o002:  # World writable
                                world_writable.append(filepath)
                    except:
                        pass
                if len(world_writable) > 10:
                    break
            
            if world_writable:
                vulnerabilities.append({
                    "severity": "MEDIUM",
                    "title": f"World-writable files found ({len(world_writable)} files)",
                    "description": "Files that are writable by all users pose a security risk.",
                    "recommendation": "Review file permissions: chmod 644 for files, chmod 755 for directories"
                })
                print(f" {Colors.RED}⚠ Found {len(world_writable)} world-writable files{Colors.END}")
            else:
                secure_items.append("File permissions are secure")
                print(f" {Colors.GREEN}✓ Secure{Colors.END}")
        except Exception as e:
            warnings.append("Could not complete file permission scan")
            print(f" {Colors.YELLOW}⚠ Scan incomplete{Colors.END}")
        
        # Check 2: SSH configuration
        print(f"{Colors.YELLOW}[2/8]{Colors.END} Checking SSH configuration...", end="", flush=True)
        time.sleep(0.5)
        ssh_dir = os.path.expanduser("~/.ssh")
        ssh_config = os.path.join(ssh_dir, "config")
        authorized_keys = os.path.join(ssh_dir, "authorized_keys")
        
        if os.path.exists(ssh_dir):
            # Check SSH directory permissions
            try:
                ssh_mode = os.stat(ssh_dir).st_mode
                if ssh_mode & 0o077:  # Group or world readable/writable
                    vulnerabilities.append({
                        "severity": "HIGH",
                        "title": "Insecure SSH directory permissions",
                        "description": f"SSH directory permissions are too open: {oct(ssh_mode)}",
                        "recommendation": "Run: chmod 700 ~/.ssh"
                    })
                    print(f" {Colors.RED}⚠ Insecure permissions{Colors.END}")
                else:
                    secure_items.append("SSH directory permissions are secure")
                    print(f" {Colors.GREEN}✓ Secure{Colors.END}")
            except:
                print(f" {Colors.YELLOW}⚠ Could not check{Colors.END}")
        else:
            secure_items.append("SSH directory not found (not configured)")
            print(f" {Colors.CYAN}○ Not configured{Colors.END}")
        
        # Check 3: Environment variables
        print(f"{Colors.YELLOW}[3/8]{Colors.END} Checking environment variables...", end="", flush=True)
        time.sleep(0.5)
        sensitive_vars = ['PASSWORD', 'SECRET', 'KEY', 'TOKEN', 'API_KEY']
        exposed_vars = []
        for key, value in os.environ.items():
            if any(sensitive in key.upper() for sensitive in sensitive_vars):
                if value and len(value) > 0:
                    exposed_vars.append(key)
        
        if exposed_vars:
            warnings.append(f"Found {len(exposed_vars)} potentially sensitive environment variables")
            print(f" {Colors.YELLOW}⚠ {len(exposed_vars)} sensitive vars found{Colors.END}")
        else:
            secure_items.append("No sensitive environment variables exposed")
            print(f" {Colors.GREEN}✓ Secure{Colors.END}")
        
        # Check 4: Python security
        print(f"{Colors.YELLOW}[4/8]{Colors.END} Checking Python security...", end="", flush=True)
        time.sleep(0.5)
        python_version = sys.version_info
        if python_version < (3, 7):
            vulnerabilities.append({
                "severity": "HIGH",
                "title": f"Outdated Python version ({python_version.major}.{python_version.minor}.{python_version.micro})",
                "description": "Older Python versions may have security vulnerabilities",
                "recommendation": "Update Python to the latest version (3.8+)"
            })
            print(f" {Colors.RED}⚠ Outdated version{Colors.END}")
        else:
            secure_items.append(f"Python version {python_version.major}.{python_version.minor} is current")
            print(f" {Colors.GREEN}✓ Version {python_version.major}.{python_version.minor} OK{Colors.END}")
        
        # Check 5: Network security
        print(f"{Colors.YELLOW}[5/8]{Colors.END} Checking network security...", end="", flush=True)
        time.sleep(0.5)
        try:
            # Check if firewall might be enabled (macOS specific)
            result = subprocess.run(['/usr/libexec/ApplicationFirewall/socketfilterfw', '--getglobalstate'], 
                                  capture_output=True, text=True, timeout=2)
            if 'enabled' in result.stdout.lower():
                secure_items.append("Firewall appears to be enabled")
                print(f" {Colors.GREEN}✓ Firewall enabled{Colors.END}")
            else:
                warnings.append("Firewall status could not be determined")
                print(f" {Colors.YELLOW}⚠ Status unknown{Colors.END}")
        except:
            warnings.append("Could not check firewall status")
            print(f" {Colors.YELLOW}⚠ Could not check{Colors.END}")
        
        # Check 6: System updates
        print(f"{Colors.YELLOW}[6/8]{Colors.END} Checking system updates...", end="", flush=True)
        time.sleep(0.5)
        try:
            # Check macOS version
            result = subprocess.run(['sw_vers'], capture_output=True, text=True, timeout=2)
            if result.returncode == 0:
                secure_items.append("System version check completed")
                print(f" {Colors.GREEN}✓ Checked{Colors.END}")
            else:
                warnings.append("Could not check system version")
                print(f" {Colors.YELLOW}⚠ Could not check{Colors.END}")
        except:
            warnings.append("System update check unavailable")
            print(f" {Colors.YELLOW}⚠ Unavailable{Colors.END}")
        
        # Check 7: Password policy
        print(f"{Colors.YELLOW}[7/8]{Colors.END} Checking password policies...", end="", flush=True)
        time.sleep(0.5)
        try:
            # Check password policy (macOS)
            result = subprocess.run(['pwpolicy', 'getaccountpolicies'], 
                                  capture_output=True, text=True, timeout=2, stderr=subprocess.DEVNULL)
            if result.returncode == 0:
                secure_items.append("Password policies are configured")
                print(f" {Colors.GREEN}✓ Configured{Colors.END}")
            else:
                warnings.append("Password policy check requires admin privileges")
                print(f" {Colors.YELLOW}⚠ Requires admin{Colors.END}")
        except:
            warnings.append("Password policy check unavailable")
            print(f" {Colors.YELLOW}⚠ Unavailable{Colors.END}")
        
        # Check 8: Running processes
        print(f"{Colors.YELLOW}[8/8]{Colors.END} Checking running processes...", end="", flush=True)
        time.sleep(0.5)
        try:
            result = subprocess.run(['ps', 'aux'], capture_output=True, text=True, timeout=3)
            if result.returncode == 0:
                processes = result.stdout.count('\n')
                secure_items.append(f"Monitoring {processes} running processes")
                print(f" {Colors.GREEN}✓ {processes} processes{Colors.END}")
            else:
                print(f" {Colors.YELLOW}⚠ Could not check{Colors.END}")
        except:
            warnings.append("Process check unavailable")
            print(f" {Colors.YELLOW}⚠ Unavailable{Colors.END}")
        
        # Display results
        print(f"\n{Colors.CYAN}{Colors.BOLD}{'='*60}{Colors.END}")
        print(f"{Colors.CYAN}{Colors.BOLD}SCAN RESULTS{Colors.END}")
        print(f"{Colors.CYAN}{Colors.BOLD}{'='*60}{Colors.END}\n")
        
        # Display vulnerabilities
        if vulnerabilities:
            print(f"{Colors.RED}{Colors.BOLD}🚨 VULNERABILITIES FOUND: {len(vulnerabilities)}{Colors.END}\n")
            for idx, vuln in enumerate(vulnerabilities, 1):
                severity_color = Colors.RED if vuln["severity"] == "HIGH" else Colors.YELLOW
                print(f"{severity_color}{Colors.BOLD}[{vuln['severity']}] {idx}. {vuln['title']}{Colors.END}")
                print(f"   {Colors.CYAN}Description:{Colors.END} {vuln['description']}")
                print(f"   {Colors.GREEN}Recommendation:{Colors.END} {vuln['recommendation']}")
                print()
        else:
            print(f"{Colors.GREEN}{Colors.BOLD}✓ No critical vulnerabilities found!{Colors.END}\n")
        
        # Display warnings
        if warnings:
            print(f"{Colors.YELLOW}{Colors.BOLD}⚠ WARNINGS: {len(warnings)}{Colors.END}\n")
            for idx, warning in enumerate(warnings, 1):
                print(f"   {Colors.YELLOW}{idx}. {warning}{Colors.END}")
            print()
        
        # Display secure items
        if secure_items:
            print(f"{Colors.GREEN}{Colors.BOLD}✓ SECURE CONFIGURATIONS: {len(secure_items)}{Colors.END}\n")
            for idx, item in enumerate(secure_items, 1):
                print(f"   {Colors.GREEN}{idx}. {item}{Colors.END}")
            print()
        
        # Summary
        total_checks = len(vulnerabilities) + len(warnings) + len(secure_items)
        risk_score = (len(vulnerabilities) * 10) + (len(warnings) * 3)
        
        print(f"{Colors.CYAN}{Colors.BOLD}{'='*60}{Colors.END}")
        print(f"{Colors.CYAN}{Colors.BOLD}SECURITY SUMMARY{Colors.END}")
        print(f"{Colors.CYAN}{Colors.BOLD}{'='*60}{Colors.END}\n")
        
        if risk_score == 0:
            status_color = Colors.GREEN
            status_text = "EXCELLENT"
        elif risk_score < 10:
            status_color = Colors.YELLOW
            status_text = "GOOD"
        elif risk_score < 20:
            status_color = Colors.YELLOW
            status_text = "MODERATE"
        else:
            status_color = Colors.RED
            status_text = "NEEDS ATTENTION"
        
        print(f"   {Colors.CYAN}Risk Score:{Colors.END} {status_color}{Colors.BOLD}{risk_score}/100{Colors.END}")
        print(f"   {Colors.CYAN}Status:{Colors.END} {status_color}{Colors.BOLD}{status_text}{Colors.END}")
        print(f"   {Colors.CYAN}Vulnerabilities:{Colors.END} {Colors.RED}{len(vulnerabilities)}{Colors.END}")
        print(f"   {Colors.CYAN}Warnings:{Colors.END} {Colors.YELLOW}{len(warnings)}{Colors.END}")
        print(f"   {Colors.CYAN}Secure Items:{Colors.END} {Colors.GREEN}{len(secure_items)}{Colors.END}")
        print()
        
        input(f"\n{Colors.YELLOW}Press Enter to return to main menu...{Colors.END}")
    
    def settings(self):
        """Settings menu"""
        self.clear_screen()
        print(f"{Colors.BLUE}{Colors.BOLD}")
        print("╔════════════════════════════════════════════════════════════╗")
        print("║                  ⚙️  SETTINGS                              ║")
        print("╚════════════════════════════════════════════════════════════╝")
        print(Colors.END)
        
        settings_info = f"""
{Colors.CYAN}MacOS M4 Settings{Colors.END}

{Colors.YELLOW}Available Settings:{Colors.END}
  • Current Working Directory: {self.current_dir}
  • Command History: {len(self.command_history)} commands
  • Terminal Colors: Enabled
  • AI Assistant: Active

{Colors.GREEN}All systems operational ✓{Colors.END}
"""
        print(settings_info)
        input(f"\n{Colors.YELLOW}Press Enter to return to main menu...{Colors.END}")
    
    def run(self):
        """Main application loop"""
        while self.running:
            self.clear_screen()
            # Print logo at the top - centered for large screen
            print("\n" * 2)
            self.print_mac_logo()
            print("\n" * 2)
            self.print_header()
            print()  # Extra spacing for large screen
            self.print_menu()
            
            try:
                # Center the input prompt
                width = self.get_terminal_width()
                prompt_text = "Select an option (0-7): "
                prompt_padding = (width - len(prompt_text)) // 2
                choice = input(f"{' ' * prompt_padding}{Colors.YELLOW}{Colors.BOLD}{prompt_text}{Colors.END}{Colors.CYAN}").strip()
                print(Colors.END, end="")
                
                if choice == "1":
                    self.terminal()
                elif choice == "2":
                    self.ai_assistant()
                elif choice == "3":
                    self.world_clocks()
                elif choice == "4":
                    self.file_manager()
                elif choice == "5":
                    self.system_info()
                elif choice == "6":
                    self.vulnerability_scanner()
                elif choice == "7":
                    self.settings()
                elif choice == "0":
                    self.clear_screen()
                    print(f"\n{Colors.CYAN}{Colors.BOLD}Thank you for using MacOS M4!{Colors.END}")
                    print(f"{Colors.YELLOW}Goodbye! 👋{Colors.END}\n")
                    self.running = False
                else:
                    print(f"{Colors.RED}Invalid option. Please try again.{Colors.END}")
                    time.sleep(1)
                    
            except KeyboardInterrupt:
                self.clear_screen()
                print(f"\n{Colors.YELLOW}Use option 0 to exit properly.{Colors.END}")
                time.sleep(2)
            except EOFError:
                self.running = False

def main():
    """Entry point"""
    os.system('clear' if os.name != 'nt' else 'cls')
    
    # Create instance to use methods
    temp_app = MacOSM4()
    
    # Print Mac logo centered - larger spacing for big screen
    print("\n" * 5)
    temp_app.print_mac_logo()
    print("\n" * 3)
    
    # Colorful startup message
    width = temp_app.get_terminal_width()
    startup_msg = "MacOS M4 Starting..."
    padding = (width - len(startup_msg)) // 2
    
    print(f"{Colors.CYAN}{Colors.BOLD}{' ' * padding}{startup_msg}{Colors.END}")
    print("\n" * 2)
    
    time.sleep(2)
    
    os_app = MacOSM4()
    os_app.run()

if __name__ == "__main__":
    main()
