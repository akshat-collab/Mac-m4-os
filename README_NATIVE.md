# MacOS M4 - Native Terminal Operating System

A complete macOS-style operating system that runs **natively in your terminal** - no web browser, no GUI dependencies! Pure Python implementation.

## 🎯 Features

### 💻 **Full Terminal with All Linux Commands**
- Complete Linux command emulation
- Commands: `ls`, `cd`, `pwd`, `cat`, `mkdir`, `touch`, `rm`, `cp`, `mv`, `grep`, `find`, `echo`, `date`, `whoami`, `uname`, `history`, `clear`
- Command history navigation
- Color-coded output
- Real directory navigation
- Full file system access

### 🤖 **Built-in AI Assistant**
- Interactive chat interface in terminal
- Helps with:
  - System tasks and commands
  - File operations
  - Programming questions
  - General information
  - Real-time assistance

### 🌍 **Live World Clocks**
- Real-time clocks for 10 major cities:
  - New York, London, Tokyo, Sydney, Dubai
  - Los Angeles, Paris, Singapore, Mumbai, Moscow
- Auto-updates every second
- Beautiful terminal display

### 📁 **File Manager**
- Browse your actual file system
- View files and directories with icons
- File sizes and details
- Current directory display

### 📊 **System Information**
- Complete system details
- Python environment info
- User information
- Current time and date

### ⚙️ **Settings**
- System configuration
- Status information

## 🎨 MacOS-Style Interface

- Beautiful ASCII art borders
- Color-coded menus and output
- macOS-inspired design
- Smooth navigation
- Professional terminal UI

## 📋 Requirements

- Python 3.6 or higher
- pytz (for timezone support)

## 🚀 Installation & Running

### 1. Install Requirements
```bash
pip install pytz
```

### 2. Run MacOS M4
```bash
python3 macos_native.py
```

That's it! The OS will start immediately in your terminal.

## 🎮 Usage Guide

### Main Menu
When you start MacOS M4, you'll see a main menu with options:

```
[1] 💻 Terminal - Full Linux command interface
[2] 🤖 AI Assistant - Intelligent help system
[3] 🌍 World Clocks - Multiple timezone clocks
[4] 📁 File Manager - Browse and manage files
[5] 📊 System Info - View system information
[6] ⚙️ Settings - System settings
[0] 🚪 Exit - Quit MacOS M4
```

### Terminal Usage
Select option 1 to enter the Terminal:

```bash
home $ ls              # List files
home $ cd Documents    # Change directory
Documents $ pwd        # Show current path
Documents $ mkdir test # Create directory
Documents $ touch file.txt  # Create file
Documents $ cat file.txt    # View file
Documents $ help       # Show all commands
Documents $ exit       # Return to main menu
```

**Available Commands:**
- Navigation: `ls`, `cd`, `pwd`
- Files: `cat`, `mkdir`, `touch`, `rm`, `cp`, `mv`
- System: `date`, `whoami`, `uname`, `history`, `clear`
- Utilities: `echo`, `grep`, `find`

### AI Assistant Usage
Select option 2 for AI help:

```
You: how do I create a file?
🤖 AI: To create files, use the Terminal:
• touch filename.txt - Create empty file
• echo "content" > file.txt - Create file with content
• mkdir dirname - Create directory

You: what's the current time?
🤖 AI: Current date and time: Monday, January 15, 2024 at 03:45:12 PM

You: exit
[Returns to main menu]
```

### World Clocks
Select option 3 to see live world times:

```
New York       │ 03:45:12 PM │ Monday, January 15, 2024
London         │ 08:45:12 PM │ Monday, January 15, 2024
Tokyo          │ 05:45:12 AM │ Tuesday, January 16, 2024
...

[Updates every second]
Press Ctrl+C to return to main menu
```

### File Manager
Select option 4 to browse files:

```
Current Directory: /home/user

Directories:
  📁 Documents
  📁 Downloads
  📁 Pictures

Files:
  📄 notes.txt (1,234 bytes)
  📄 script.py (5.2 KB)
```

## 🎨 Color Scheme

MacOS M4 uses beautiful terminal colors:
- **Cyan**: Headers and titles
- **Green**: Success messages and prompts
- **Yellow**: Warnings and highlights
- **Red**: Errors
- **Blue**: Directories and AI responses
- **Purple**: Main headers

## ⌨️ Keyboard Shortcuts

### Terminal
- `Enter` - Execute command
- `Ctrl+C` - Cancel (shows help message)
- Type `exit` or `quit` - Return to main menu

### World Clocks
- `Ctrl+C` - Return to main menu

### Other Apps
- `Enter` - Continue/Return to main menu

## 📖 Command Examples

### File Operations
```bash
$ mkdir myproject          # Create directory
$ cd myproject             # Enter directory
$ touch README.md          # Create file
$ echo "Hello" > hello.txt # Create file with content
$ cat hello.txt            # View file contents
$ ls -l                    # Detailed file listing
$ cd ..                    # Go back one directory
$ pwd                      # Show current location
```

### System Commands
```bash
$ date                     # Show current date/time
$ whoami                   # Show current user
$ uname -a                 # Show system info
$ history                  # Show command history
$ clear                    # Clear the screen
```

### Navigation
```bash
$ cd ~                     # Go to home directory
$ cd /path/to/dir          # Absolute path
$ cd Documents             # Relative path
$ cd ..                    # Parent directory
$ ls                       # List current directory
$ ls /etc                  # List specific directory
```

## 🛠️ Technical Details

### Architecture
- **Language**: Pure Python 3
- **No Dependencies**: Except pytz for timezones
- **No GUI**: Runs entirely in terminal
- **ANSI Colors**: Beautiful color output
- **Cross-platform**: Works on Linux, macOS, and Windows (with color support)

### File Structure
```
macos_native.py
├── MacOSM4 Class
│   ├── Terminal Module
│   ├── AI Assistant Module
│   ├── World Clocks Module
│   ├── File Manager Module
│   ├── System Info Module
│   └── Settings Module
└── Main Loop
```

### Command Execution
- Built-in commands: Implemented in Python
- System commands: Executed via subprocess
- File operations: Direct filesystem access
- Safety: 5-second timeout on system commands

## 🎯 Use Cases

- **Learning Linux**: Practice commands safely
- **System Administration**: Quick file management
- **Development**: Terminal operations
- **Education**: Teaching OS concepts
- **Productivity**: Multiple timezone tracking
- **AI Help**: Instant command assistance

## 🔒 Security

- Runs with your user permissions
- No elevated privileges required
- Safe command execution
- Timeout protection on external commands
- Read/write access limited to user directories

## 🚀 Performance

- **Instant startup**: No loading delays
- **Low resource usage**: Pure Python efficiency
- **No network required**: Fully offline capable
- **Fast command execution**: Direct system calls

## 💡 Tips

1. **Command History**: Use Terminal to see all commands with `history`
2. **Quick Navigation**: Use `cd ~` to return home instantly
3. **File Viewing**: Use `cat filename` to view file contents
4. **AI Help**: Ask the AI assistant for command syntax help
5. **World Time**: Check multiple timezones simultaneously
6. **Color Output**: Directories are blue, files are green

## 🐛 Troubleshooting

**Colors not showing:**
- Make sure your terminal supports ANSI colors
- Most modern terminals do by default

**Permission denied errors:**
- Some system directories require elevated privileges
- Use `sudo` for system-level operations if needed

**Command not found:**
- Type `help` in Terminal to see available commands
- Use system commands with caution

**Module not found (pytz):**
```bash
pip install pytz
```

## 📝 Future Enhancements

Potential additions:
- Text editor (nano-style)
- Process manager
- Network tools
- Package manager
- System monitor
- Custom themes
- Plugin system

## 🎉 Enjoy MacOS M4!

A complete operating system interface right in your terminal!

## 📄 License

Free to use for educational and personal projects.

---

**Made with ❤️ in Pure Python**
