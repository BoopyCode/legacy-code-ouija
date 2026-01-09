#!/usr/bin/env python3
"""Legacy Code Ouija Board - Communicate with code ghosts."""

import random
import sys
import time

class OuijaBoard:
    """Spiritual interface to departed developers' intentions."""
    
    def __init__(self):
        self.responses = [
            "It's a feature, not a bug",
            "The business required it",
            "Performance optimization (somehow)",
            "Temporary fix that became permanent",
            "The framework made me do it",
            "It worked on my machine",
            "The spec was unclear",
            "We were going to refactor it later",
            "Security through obscurity",
            "The previous developer did this",
            "It passed all tests (we had none)",
            "The deadline was yesterday",
            "Copy-pasted from Stack Overflow",
            "The database schema changed",
            "It made sense at 3 AM"
        ]
        
    def ask(self, question):
        """Ask the spirits why this code exists."""
        print(f"\nOuija Board activated...")
        print(f"Question: {question}")
        
        # Dramatic pause for spiritual connection
        for _ in range(3):
            print(".", end="", flush=True)
            time.sleep(0.5)
        
        print(f"\n\nThe spirits say:\n")
        print(f"\"{random.choice(self.responses)}\"")
        print(f"\n(Confidence: {random.randint(1, 100)}%)")
        
    def analyze_file(self, filename):
        """Automatically divine file's purpose."""
        try:
            with open(filename, 'r') as f:
                lines = f.readlines()
                
            print(f"\nAnalyzing {filename}...")
            print(f"Lines: {len(lines)}")
            
            # Deep spiritual analysis
            complexity = min(100, len(lines) // 10)
            wtf_factor = random.randint(complexity, 100)
            
            print(f"Spiritual Complexity: {complexity}%")
            print(f"WTF Factor: {wtf_factor}%")
            print(f"Recommended: {'Burn it' if wtf_factor > 80 else 'Pray'}")
            
        except FileNotFoundError:
            print(f"File not found. The spirits have hidden it from you.")

def main():
    """Summon the code ghosts."""
    board = OuijaBoard()
    
    if len(sys.argv) > 1:
        board.analyze_file(sys.argv[1])
    else:
        # Interactive seance
        print("\n=== LEGACY CODE OUIJA BOARD ===")
        print("Ask why the legacy code is the way it is...")
        print("(Press Ctrl+C when you've had enough spiritual abuse)")
        
        while True:
            question = input("\nYour question: ").strip()
            if question.lower() in ['quit', 'exit', '']:
                break
            board.ask(question)

if __name__ == "__main__":
    main()