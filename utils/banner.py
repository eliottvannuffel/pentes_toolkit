#!/usr/bin/env python3
"""
Banner utility for Pentest Toolkit with cool animations and artwork
"""

import time
import random
import sys
from colorama import init, Fore, Style, Back

# Initialize colorama
init(autoreset=True)

def clear_screen():
    """Clear the terminal screen"""
    print("\033[2J\033[H", end="")

def print_loading_animation(duration=2):
    """Print a cool loading animation"""
    frames = [
        "⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"
    ]
    colors = [Fore.RED, Fore.YELLOW, Fore.GREEN, Fore.CYAN, Fore.BLUE, Fore.MAGENTA]
    
    start_time = time.time()
    frame_idx = 0
    color_idx = 0
    
    print(f"\n{Fore.CYAN}🚀 Initializing Pentest Toolkit...{Style.RESET_ALL}")
    
    while time.time() - start_time < duration:
        color = colors[color_idx % len(colors)]
        frame = frames[frame_idx % len(frames)]
        
        print(f"\r{color}{frame} Loading modules... {Style.RESET_ALL}", end="", flush=True)
        
        time.sleep(0.1)
        frame_idx += 1
        
        if frame_idx % 10 == 0:
            color_idx += 1
    
    print(f"\r{Fore.GREEN}✅ Toolkit ready!{Style.RESET_ALL}")

def print_matrix_effect():
    """Print a Matrix-style effect"""
    matrix_chars = "01"
    colors = [Fore.GREEN, Fore.LIGHTGREEN_EX]
    
    print(f"\n{Fore.GREEN}🔮 Matrix Security Protocol Activated{Style.RESET_ALL}")
    
    for i in range(3):
        line = ""
        for j in range(20):
            char = random.choice(matrix_chars)
            color = random.choice(colors)
            line += f"{color}{char}{Style.RESET_ALL}"
        print(f"  {line}")
        time.sleep(0.2)

def print_cyber_art():
    """Print cyber-themed ASCII art"""
    cyber_art = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║  {Fore.RED}██╗   ██╗██╗███╗   ███╗███████╗██████╗  ██████╗ ██████╗ ████████╗{Fore.CYAN}              ║
║  {Fore.RED}██║   ██║██║████╗ ████║██╔════╝██╔══██╗██╔═══██╗██╔══██╗╚══██╔══╝{Fore.CYAN}              ║
║  {Fore.RED}██║   ██║██║██╔████╔██║█████╗  ██████╔╝██║   ██║██████╔╝   ██║{Fore.CYAN}                 ║
║  {Fore.RED}╚██╗ ██╔╝██║██║╚██╔╝██║██╔══╝  ██╔══██╗██║   ██║██╔═══╝    ██║{Fore.CYAN}                 ║
║  {Fore.RED} ╚████╔╝ ██║██║ ╚═╝ ██║███████╗██║  ██║╚██████╔╝██║        ██║{Fore.CYAN}                 ║
║  {Fore.RED}  ╚═══╝  ╚═╝╚═╝     ╚═╝╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚═╝        ╚═╝{Fore.CYAN}                 ║
║                                                                              ║
║  {Fore.YELLOW}██████╗ ███████╗███╗   ██╗████████╗███████╗███████╗████████╗{Fore.CYAN}              ║
║  {Fore.YELLOW}██╔══██╗██╔════╝████╗  ██║╚══██╔══╝██╔════╝██╔════╝╚══██╔══╝{Fore.CYAN}              ║
║  {Fore.YELLOW}██████╔╝█████╗  ██╔██╗ ██║   ██║   █████╗  ███████╗   ██║{Fore.CYAN}                 ║
║  {Fore.YELLOW}██╔═══╝ ██╔══╝  ██║╚██╗██║   ██║   ██╔══╝  ╚════██║   ██║{Fore.CYAN}                 ║
║  {Fore.YELLOW}██║     ███████╗██║ ╚████║   ██║   ███████╗███████║   ██║{Fore.CYAN}                 ║
║  {Fore.YELLOW}╚═╝     ╚══════╝╚═╝  ╚═══╝   ╚═╝   ╚══════╝╚══════╝   ╚═╝{Fore.CYAN}                 ║
║                                                                              ║
║  {Fore.GREEN}███████╗ ██████╗  ██████╗ ██╗  ██╗██╗████████╗{Fore.CYAN}                          ║
║  {Fore.GREEN}╚══██╔══╝██╔═══██╗██╔═══██╗██║ ██╔╝██║╚══██╔══╝{Fore.CYAN}                          ║
║  {Fore.GREEN}   ██║   ██║   ██║██║   ██║█████╔╝ ██║   ██║{Fore.CYAN}                             ║
║  {Fore.GREEN}   ██║   ██║   ██║██║   ██║██╔═██╗ ██║   ██║{Fore.CYAN}                             ║
║  {Fore.GREEN}   ██║   ╚██████╔╝╚██████╔╝██║  ██╗██║   ██║{Fore.CYAN}                             ║
║  {Fore.GREEN}   ╚═╝    ╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚═╝   ╚═╝{Fore.CYAN}                             ║
║                                                                              ║
║  {Fore.MAGENTA}Comprehensive Penetration Testing Framework{Fore.CYAN}                                ║
║  {Fore.MAGENTA}Version 1.0.0 - Cyber Security Suite{Fore.CYAN}                                      ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
"""
    print(cyber_art)

def print_animated_warning():
    """Print animated warning message"""
    warning_frames = [
        f"{Fore.RED}⚠️  WARNING: This tool is for educational and authorized testing purposes only.{Style.RESET_ALL}",
        f"{Fore.YELLOW}⚠️  WARNING: This tool is for educational and authorized testing purposes only.{Style.RESET_ALL}",
        f"{Fore.RED}⚠️  WARNING: This tool is for educational and authorized testing purposes only.{Style.RESET_ALL}"
    ]
    
    for frame in warning_frames:
        print(f"\r{frame}", end="", flush=True)
        time.sleep(0.5)
    
    print(f"\n{Fore.YELLOW}⚠️  Only use against systems you own or have explicit permission to test.{Style.RESET_ALL}")

def print_module_highlights():
    """Print animated module highlights"""
    modules = [
        ("🔧 HTTP/1.1 Desync Exploitation Framework", Fore.RED),
        ("🔍 HTTP/1.1 Scanner with Auto-Discovery", Fore.GREEN),
        ("🛡️  Vulnerable Test Server", Fore.BLUE),
        ("🌐 Advanced Network Scanner", Fore.CYAN),
        ("🔐 Advanced Web Vulnerability Scanner", Fore.MAGENTA),
        ("📡 Advanced Reconnaissance", Fore.YELLOW),
        ("⚡ Advanced Exploitation Framework", Fore.RED),
        ("📊 Advanced Report Generator", Fore.GREEN),
        ("🔧 SharePoint Exploitation Framework", Fore.RED),
        ("🔍 SharePoint Vulnerability Scanner", Fore.CYAN),
        ("🍎 macOS Sploitlight Exploitation Framework", Fore.MAGENTA)
    ]
    
    print(f"\n{Fore.CYAN}🔧 Available Modules:{Style.RESET_ALL}")
    
    for module, color in modules:
        print(f"{color}  • {module}{Style.RESET_ALL}")
        time.sleep(0.1)

def print_usage_info():
    """Print animated usage information"""
    usage_info = [
        f"{Fore.BLUE}📖 Usage: python3 main.py [module] [options]{Style.RESET_ALL}",
        f"{Fore.BLUE}📖 Help:  python3 main.py --help{Style.RESET_ALL}",
        f"{Fore.BLUE}📖 List:  python3 main.py list{Style.RESET_ALL}"
    ]
    
    for info in usage_info:
        print(info)
        time.sleep(0.2)

def print_banner():
    """Print the enhanced animated pentest toolkit banner"""
    # Clear screen for clean display
    clear_screen()
    
    # Print loading animation
    print_loading_animation(1.5)
    
    # Print Matrix effect
    print_matrix_effect()
    
    # Print main cyber art banner
    print_cyber_art()
    
    # Print animated warning
    print_animated_warning()
    
    # Print module highlights
    print_module_highlights()
    
    # Print usage info
    print_usage_info()
    
    # Final flourish
    print(f"\n{Fore.GREEN}🚀 Ready to hack the planet! (responsibly){Style.RESET_ALL}\n")

def print_mini_banner():
    """Print a smaller version of the banner for module outputs"""
    mini_banner = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════════════════════╗
║  {Fore.RED}PENTEST TOOLKIT{Fore.CYAN} - Comprehensive Penetration Testing Framework v1.0.0        ║
╚══════════════════════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
"""
    print(mini_banner)

def print_progress_bar(current, total, width=50):
    """Print an animated progress bar"""
    progress = int(width * current / total)
    bar = f"[{'=' * progress}{' ' * (width - progress)}]"
    percentage = int(100 * current / total)
    
    print(f"\r{Fore.CYAN}Progress: {bar} {percentage}%{Style.RESET_ALL}", end="", flush=True)
    
    if current == total:
        print()  # New line when complete

def print_spinning_cursor():
    """Print a spinning cursor animation"""
    frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
    return frames[int(time.time() * 10) % len(frames)]
