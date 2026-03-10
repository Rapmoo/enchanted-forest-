import time
import random

def slow_print(text, delay=0.03):
    """Print text with a typing effect"""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def display_title():
    """Display game title"""
    print("=" * 60)
    print("🐉 THE ENCHANTED FOREST: A QUEST FOR THE LOST CRYSTAL 🐉")
    print("=" * 60)
    time.sleep(1)

def get_player_name():
    """Get and validate player name"""
    while True:
        name = input("\n🧝 What is your name, adventurer? ").strip()
        if name and not name.isdigit():
            return name.title()
        else:
            print("❌ Please enter a valid name!")

def show_inventory(inventory):
    """Display player's inventory"""
    if inventory:
        print(f"\n🎒 Your inventory: {', '.join(inventory)}")
    else:
        print("\n🎒 Your inventory is empty")

def game_over(reason, name, inventory):
    """Handle game over scenarios"""
    print("\n" + "💀" * 20)
    slow_print(f"GAME OVER, {name}!")
    print(f"Reason: {reason}")
    show_inventory(inventory)
    print("💀" * 20)
    
    # Ask to play again
    play_again = input("\n🔄 Would you like to try again? (yes/no): ").lower()
    if play_again in ['yes', 'y']:
        return True
    return False

def win_game(name, inventory, ending_type="normal"):
    """Handle winning scenarios"""
    print("\n" + "✨" * 25)
    slow_print(f"CONGRATULATIONS, {name}! YOU WIN! ✨")
    
    if ending_type == "gold":
        slow_print("🏆 The stranger's gold makes you rich beyond your dreams!")
    elif ending_type == "crystal":
        slow_print("💎 The ancient crystal glows with power as you claim your prize!")
    elif ending_type == "magic":
        slow_print("🦄 The unicorn grants you eternal happiness in the forest!")
    
    show_inventory(inventory)
    print("✨" * 25)

# Main game
display_title()

# Player setup
player_name = get_player_name()
slow_print(f"\nWelcome, {player_name}, to the Enchanted Forest!")
slow_print("Legends speak of a magical crystal hidden deep within...")
time.sleep(1)

# Game variables
inventory = []
score = 0
game_active = True

# Opening scene
print("\n" + "🌲" * 20)
slow_print("You stand at the edge of an ancient, misty forest.")
slow_print("The path splits in two directions: one veers LEFT through dark woods,")
slow_print("the other goes RIGHT toward a crumbling stone bridge.")
show_inventory(inventory)

# First choice
choice1 = input("\n🔮 Which path will you choose? (left/right): ").lower().strip()

if choice1 == "left":
    # Left path - Forest adventure
    slow_print("\n🌳 You venture into the dark forest. Strange sounds echo around you...")
    
    choice2 = input("\nYou reach a rushing river. Do you SWIM across or FOLLOW it upstream? ").lower().strip()
    
    if choice2 == "swim":
        swim_skill = random.randint(1, 10)
        if swim_skill > 5:
            slow_print("🏊 Your strong swimming skills carry you across safely!")
            inventory.append("Wet Map")
            score += 10
            
            choice3 = input("\nOn the other side, you find a cave. Do you ENTER or IGNORE it? ").lower().strip()
            
            if choice3 == "enter":
                slow_print("🐻 Inside, you find a sleeping bear and a glowing crystal behind it!")
                choice4 = input("Do you SNEAK past the bear or WAIT for it to wake? ").lower().strip()
                
                if choice4 == "sneak":
                    sneak_roll = random.randint(1, 6)
                    if sneak_roll > 2:
                        slow_print("🤫 You silently grab the crystal and escape!")
                        inventory.append("Ancient Crystal")
                        score += 50
                        win_game(player_name, inventory, "crystal")
                    else:
                        game_over("You stepped on a twig and woke the bear!", player_name, inventory)
                else:
                    slow_print("🕰️ You wait patiently. The bear wakes, but simply walks away!")
                    inventory.append("Bear Fur")
                    score += 20
                    win_game(player_name, inventory)
            else:
                game_over("You missed the crystal and got lost forever!", player_name, inventory)
        else:
            game_over("The current was too strong and you drowned!", player_name, inventory)
    
    elif choice2 == "follow":
        slow_print("🚶 You follow the river and discover a hidden waterfall!")
        inventory.append("Magic Water")
        score += 15
        
        choice3 = input("\nBehind the waterfall is an entrance. Do you GO IN or TURN BACK? ").lower().strip()
        
        if choice3 == "go in":
            slow_print("🌈 Inside, you find a unicorn that offers to guide you!")
            choice4 = input("Do you TRUST the unicorn or REFUSE its help? ").lower().strip()
            
            if choice4 == "trust":
                slow_print("🦄 The unicorn leads you to a field of treasures!")
                inventory.append("Unicorn Hair")
                score += 30
                win_game(player_name, inventory, "magic")
            else:
                game_over("The unicorn disappears and you're trapped forever!", player_name, inventory)
        else:
            game_over("You turned back and fell into a trap!", player_name, inventory)
    else:
        game_over("You hesitated and were caught by forest spirits!", player_name, inventory)

elif choice1 == "right":
    # Right path - Bridge adventure
    slow_print("\n🌁 You approach an ancient stone bridge spanning a deep canyon.")
    
    choice2 = input("\nThe bridge looks unstable. Do you CROSS carefully or SEARCH for another way? ").lower().strip()
    
    if choice2 == "cross":
        bridge_roll = random.randint(1, 8)
        if bridge_roll > 3:
            slow_print("🎭 You make it across! On the other side stands a mysterious stranger.")
            inventory.append("Bridge Token")
            score += 10
            
            choice3 = input("\nThe stranger offers you a choice: TRADE your token or TALK to them. ").lower().strip()
            
            if choice3 == "talk":
                slow_print("💬 'I've been waiting for someone brave enough to cross,' the stranger says.")
                choice4 = input("They offer you two chests: GOLD chest or SILVER chest. Which do you choose? ").lower().strip()
                
                if choice4 == "gold":
                    slow_print("💰 The chest contains ancient gold coins!")
                    inventory.append("Gold Coins")
                    score += 40
                    win_game(player_name, inventory, "gold")
                elif choice4 == "silver":
                    slow_print("🔮 The chest contains a magical compass!")
                    inventory.append("Magic Compass")
                    score += 35
                    win_game(player_name, inventory)
                else:
                    game_over("The stranger vanishes and takes the chests with them!", player_name, inventory)
            
            elif choice3 == "trade":
                trade_roll = random.randint(1, 10)
                if trade_roll > 7:
                    slow_print("🎁 The stranger gives you a map to the crystal!")
                    inventory.append("Treasure Map")
                    score += 25
                    win_game(player_name, inventory)
                else:
                    game_over("The stranger tricks you and takes everything!", player_name, inventory)
            else:
                game_over("The stranger gets angry and pushes you off the bridge!", player_name, inventory)
        else:
            game_over("The bridge collapses beneath you!", player_name, inventory)
    
    elif choice2 == "search":
        slow_print("🔍 You find a hidden path along the canyon wall.")
        inventory.append("Rope")
        score += 15
        
        choice3 = input("\nThe path leads to an ancient temple. Do you ENTER or EXPLORE outside? ").lower().strip()
        
        if choice3 == "enter":
            slow_print("🏛️ Inside, you see puzzles and traps guarding a pedestal.")
            
            # Simple puzzle
            slow_print("\n🧩 A riddle appears on the wall:")
            slow_print("'I speak without a mouth and hear without ears. I have no body, but I come alive with wind.'")
            riddle_answer = input("What am I? ").lower().strip()
            
            if riddle_answer == "echo":
                slow_print("✨ The wall slides open, revealing the crystal!")
                inventory.append("Ancient Crystal")
                score += 50
                win_game(player_name, inventory, "crystal")
            else:
                game_over("A trap activates and you're sealed inside!", player_name, inventory)
        else:
            game_over("You slip and fall into the canyon!", player_name, inventory)
    else:
        game_over("A gust of wind knocks you off the bridge!", player_name, inventory)

else:
    game_over("You couldn't decide and the forest consumed you!", player_name, inventory)

# Final statistics if they won
if 'crystal' in str(inventory).lower() or score >= 50:
    print("\n" + "📊" * 15)
    print(f"FINAL STATISTICS FOR {player_name.upper()}")
    print(f"🏆 Score: {score}")
    print(f"🎒 Items collected: {len(inventory)}")
    show_inventory(inventory)
    print("📊" * 15)

print(f"\n🌟 Thank you for playing, {player_name}! 🌟")