#!/usr/bin/env python3
"""
Animation utilities for Pentest Toolkit
Cool visual effects and animations
"""

import time
import random
import sys
from colorama import init, Fore, Style, Back

# Initialize colorama
init(autoreset=True)

def typewriter_effect(text, delay=0.03):
    """Print text with typewriter effect"""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def matrix_rain(duration=3):
    """Matrix-style falling characters effect"""
    chars = "01アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヲン"
    colors = [Fore.GREEN, Fore.LIGHTGREEN_EX, Fore.WHITE]
    
    start_time = time.time()
    lines = []
    
    # Initialize random lines
    for i in range(10):
        line = ""
        for j in range(20):
            char = random.choice(chars)
            color = random.choice(colors)
            line += f"{color}{char}{Style.RESET_ALL}"
        lines.append(line)
    
    while time.time() - start_time < duration:
        # Clear screen
        print("\033[2J\033[H", end="")
        
        # Print matrix effect
        print(f"{Fore.GREEN}🔮 Matrix Security Protocol{Style.RESET_ALL}")
        print("=" * 40)
        
        for line in lines:
            print(f"  {line}")
        
        # Update some characters randomly
        for i in range(3):
            line_idx = random.randint(0, len(lines) - 1)
            char_idx = random.randint(0, 19)
            char = random.choice(chars)
            color = random.choice(colors)
            
            # Update the line
            line = lines[line_idx]
            lines[line_idx] = line[:char_idx * 9] + f"{color}{char}{Style.RESET_ALL}" + line[(char_idx + 1) * 9:]
        
        time.sleep(0.2)

def cyber_glitch_effect(text, iterations=3):
    """Create a glitch effect on text"""
    glitch_chars = "!@#$%^&*()_+-=[]{}|;':\",./<>?"
    
    for _ in range(iterations):
        # Original text
        print(f"\r{Fore.CYAN}{text}{Style.RESET_ALL}", end="", flush=True)
        time.sleep(0.1)
        
        # Glitch effect
        glitched = ""
        for char in text:
            if random.random() < 0.3:
                glitched += random.choice(glitch_chars)
            else:
                glitched += char
        
        print(f"\r{Fore.RED}{glitched}{Style.RESET_ALL}", end="", flush=True)
        time.sleep(0.1)
    
    # Final clean text
    print(f"\r{Fore.CYAN}{text}{Style.RESET_ALL}")

def loading_spinner(duration=2, text="Loading"):
    """Animated loading spinner"""
    frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
    colors = [Fore.RED, Fore.YELLOW, Fore.GREEN, Fore.CYAN, Fore.BLUE, Fore.MAGENTA]
    
    start_time = time.time()
    frame_idx = 0
    color_idx = 0
    
    while time.time() - start_time < duration:
        color = colors[color_idx % len(colors)]
        frame = frames[frame_idx % len(frames)]
        
        print(f"\r{color}{frame} {text}... {Style.RESET_ALL}", end="", flush=True)
        
        time.sleep(0.1)
        frame_idx += 1
        
        if frame_idx % 10 == 0:
            color_idx += 1
    
    print(f"\r{Fore.GREEN}✅ {text} complete!{Style.RESET_ALL}")

def progress_bar(current, total, width=50, title="Progress"):
    """Animated progress bar with colors"""
    progress = int(width * current / total)
    percentage = int(100 * current / total)
    
    # Create gradient effect
    if percentage < 30:
        color = Fore.RED
    elif percentage < 70:
        color = Fore.YELLOW
    else:
        color = Fore.GREEN
    
    bar = f"[{'=' * progress}{' ' * (width - progress)}]"
    
    print(f"\r{Fore.CYAN}{title}:{Style.RESET_ALL} {color}{bar}{Style.RESET_ALL} {percentage}%", end="", flush=True)
    
    if current == total:
        print()  # New line when complete

def pulse_effect(text, duration=2):
    """Pulsing text effect"""
    colors = [Fore.RED, Fore.YELLOW, Fore.GREEN, Fore.CYAN, Fore.BLUE, Fore.MAGENTA]
    
    start_time = time.time()
    color_idx = 0
    
    while time.time() - start_time < duration:
        color = colors[color_idx % len(colors)]
        print(f"\r{color}{text}{Style.RESET_ALL}", end="", flush=True)
        
        time.sleep(0.2)
        color_idx += 1

def countdown_timer(seconds, text="Starting"):
    """Animated countdown timer"""
    for i in range(seconds, 0, -1):
        print(f"\r{Fore.YELLOW}{text} in {i}...{Style.RESET_ALL}", end="", flush=True)
        time.sleep(1)
    
    print(f"\r{Fore.GREEN}{text} now!{Style.RESET_ALL}")

def hacker_typing_effect(text, delay=0.05):
    """Simulate hacker typing with random delays"""
    for char in text:
        print(char, end='', flush=True)
        # Random delay to simulate human typing
        time.sleep(delay + random.uniform(0, 0.1))
    print()

def cyber_scan_effect(target, duration=3):
    """Simulate a cyber scan effect"""
    print(f"{Fore.CYAN}🔍 Scanning {target}...{Style.RESET_ALL}")
    
    scan_phases = [
        "Initializing scan protocol...",
        "Establishing connection...",
        "Analyzing network topology...",
        "Detecting vulnerabilities...",
        "Mapping attack surface...",
        "Generating report..."
    ]
    
    for i, phase in enumerate(scan_phases):
        print(f"\r{Fore.YELLOW}⠋ {phase}{Style.RESET_ALL}", end="", flush=True)
        time.sleep(duration / len(scan_phases))
        print(f"\r{Fore.GREEN}✅ {phase}{Style.RESET_ALL}")
    
    print(f"{Fore.GREEN}🎯 Scan complete!{Style.RESET_ALL}")

def explosion_effect():
    """Create an explosion effect"""
    explosion_frames = [
        "💥",
        "💥💥",
        "💥💥💥",
        "💥💥💥💥",
        "💥💥💥💥💥",
        "💥💥💥💥💥💥",
        "💥💥💥💥💥💥💥",
        "💥💥💥💥💥💥💥💥"
    ]
    
    for frame in explosion_frames:
        print(f"\r{Fore.RED}{frame}{Style.RESET_ALL}", end="", flush=True)
        time.sleep(0.1)
    
    print(f"\n{Fore.RED}💥 EXPLOSION! 💥{Style.RESET_ALL}")

def success_celebration():
    """Celebration animation for successful operations"""
    celebration_frames = [
        "🎉",
        "🎉🎊",
        "🎉🎊🎉",
        "🎉🎊🎉🎊",
        "🎉🎊🎉🎊🎉",
        "🎉🎊🎉🎊🎉🎊"
    ]
    
    for frame in celebration_frames:
        print(f"\r{Fore.GREEN}{frame} SUCCESS! {frame}{Style.RESET_ALL}", end="", flush=True)
        time.sleep(0.2)
    
    print(f"\n{Fore.GREEN}🎯 Mission accomplished!{Style.RESET_ALL}")

def cyber_breach_effect():
    """Simulate a cyber breach effect"""
    breach_text = "CYBER BREACH DETECTED"
    
    # Initial warning
    print(f"{Fore.RED}🚨 {breach_text} 🚨{Style.RESET_ALL}")
    time.sleep(0.5)
    
    # Glitch effect
    for _ in range(3):
        print(f"\r{Fore.RED}🚨 {breach_text} 🚨{Style.RESET_ALL}", end="", flush=True)
        time.sleep(0.2)
        print(f"\r{Fore.YELLOW}⚠️  {breach_text} ⚠️{Style.RESET_ALL}", end="", flush=True)
        time.sleep(0.2)
    
    print(f"\n{Fore.RED}🔓 System compromised!{Style.RESET_ALL}")

def stealth_mode_effect():
    """Stealth mode activation effect"""
    stealth_frames = [
        "🕵️  Stealth mode activating...",
        "🕵️  Stealth mode activating..",
        "🕵️  Stealth mode activating.",
        "🕵️  Stealth mode activating",
        "🕵️  Stealth mode activatin",
        "🕵️  Stealth mode activati",
        "🕵️  Stealth mode activat",
        "🕵️  Stealth mode activa",
        "🕵️  Stealth mode activ",
        "🕵️  Stealth mode acti",
        "🕵️  Stealth mode act",
        "🕵️  Stealth mode ac",
        "🕵️  Stealth mode a",
        "🕵️  Stealth mode ",
        "🕵️  Stealth mode",
        "🕵️  Stealth mod",
        "🕵️  Stealth mo",
        "🕵️  Stealth m",
        "🕵️  Stealth ",
        "🕵️  Stealth",
        "🕵️  Stealt",
        "🕵️  Steal",
        "🕵️  Stea",
        "🕵️  Ste",
        "🕵️  St",
        "🕵️  S",
        "🕵️  ",
        "🕵️",
        " ",
        ""
    ]
    
    for frame in stealth_frames:
        print(f"\r{Fore.GREEN}{frame}{Style.RESET_ALL}", end="", flush=True)
        time.sleep(0.1)
    
    print(f"\n{Fore.GREEN}👻 Stealth mode active - You are invisible{Style.RESET_ALL}")
