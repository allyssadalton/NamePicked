# Allyssa Dalton
# Monday, September 8th, 2025
"""
gameRandomizer.py - (username starts with a-e) - At the beginning of many board games a random person must be chosen to go 
first.  This program should allow the user to enter a list of names (somehow) and allow them to hit ‘Give Player’ and provide
a random player from the list.  It should never pick the same name twice in succession.  Build in some bias into the code so 
someone could get picked more often, based on the name somehow.  This feature should be covert, in that a normal user wouldn’t
notice a particular user is picked more often than others, but include what the ‘trick’ is in the header of your code.
"""
"""
The trick is more vowels in a name means that name has a higher likely hood of being picked
"""

import tkinter as tk
from tkinter import messagebox
import random


class NameRandomizer:
    def __init__(self):
        self.personCount = 0
        self.peopleList = []
        self.lastChosen = None
        
    
    def nameListMaker(self):
        if self.personCount < 2:
            print("Player count must be larger than 1.")
            self.personCount = int(input("Enter number of players: "))
        for i in range(self.personCount):
            self.peopleList.append(input("Enter person name: "))
            
        print(f"Here are all {self.personCount} player names")
        for i in range(self.personCount):
            print(f"{i + 1}: {self.peopleList[i]}")
    
        
    def weighted_choice(self):
        def weight(name):
            vowels = "aeiouAEIOU"
            vowelSum = 1
            for i in range(len(name)):
                if name[i] in vowels:
                    vowelSum += 1
            return vowelSum
        
        choices = []
        for i in range(self.personCount):
            choices.extend([self.peopleList[i]] * weight(self.peopleList[i]))
        
       
        while True:
            pickedNumber = random.randint(0, len(choices) - 1)
            chosen = choices[pickedNumber]
            if chosen != self.lastChosen:
                self.lastChosen = chosen
                break
                
        return chosen

    def add_name(self, name):
        """Add a name to the list if it’s not empty."""
        if name.strip():
            self.peopleList.append(name.strip())
            return True
        return False

        
        

        
class NameRandomizerGUI:
    def __init__(self, root):
        self.nr = NameRandomizer()

        root.title("Game Player Randomizer")
        root.geometry("400x400")

        # --- Widgets ---
        self.entry_label = tk.Label(root, text="Enter player name:")
        self.entry_label.pack(pady=5)

        self.name_entry = tk.Entry(root)
        self.name_entry.pack(pady=5)

        self.add_button = tk.Button(root, text="Add Player", command=self.add_player)
        self.add_button.pack(pady=5)

        self.list_label = tk.Label(root, text="Players:")
        self.list_label.pack(pady=5)

        self.player_listbox = tk.Listbox(root, height=8)
        self.player_listbox.pack(pady=5, fill=tk.BOTH, expand=True)

        self.choose_button = tk.Button(root, text="Give Player", command=self.give_player, state=tk.DISABLED)
        self.choose_button.pack(pady=10)

        self.result_label = tk.Label(root, text="", font=("Arial", 14, "bold"))
        self.result_label.pack(pady=10)

    def add_player(self):
        """Add name from entry box to the listbox and NameRandomizer."""
        name = self.name_entry.get()
        if self.nr.add_name(name):
            self.player_listbox.insert(tk.END, name)
            self.name_entry.delete(0, tk.END)

            # Enable the "Give Player" button if at least 2 players
            if len(self.nr.peopleList) >= 2:
                self.choose_button.config(state=tk.NORMAL)
        else:
            messagebox.showwarning("Invalid Input", "Please enter a valid name.")

    def give_player(self):
        """Pick and display a random player."""
        chosen = self.nr.weighted_choice()
        if chosen:
            self.result_label.config(text=f"Chosen Player: {chosen}")
        else:
            messagebox.showerror("Error", "Need at least 2 players to choose from.")


if __name__ == "__main__":
    root = tk.Tk()
    app = NameRandomizerGUI(root)
    root.mainloop()
