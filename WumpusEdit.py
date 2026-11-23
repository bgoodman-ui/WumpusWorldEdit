import random

"I for ice, B for Bumbus"
"ijkl to look, x to shoot"
"need to make bow shoot one block ahead in direction you are looking"
class WumpusWorld:
    DIRECTIONS = {'W': (1, 0), 'S': (-1, 0), 'A': (0, -1), 'D': (0, 1)}
    OFFSETS = {'up': (1,0), 'down': (-1, 0), 'left': (0, -1), 'right': (0, 1)}
    AIMING = {'I': (1, 0), 'K': (-1, 0), 'J': (0, -1), 'L': (0, 1)}

    def __init__(self, show_letters = False):
        self.grid_size = 10
        self.agent_pos = [0, 0]  # Starts at bottom-left (0,0)
        self.aiming_pos = [0, 0] #Not aiming yet, so start with same pos as asent (0, 0)
        self.agent_alive = True
        self.wumpus_alive = True
        self.bumbus_alive = True
        self.pumnus_around = True
        self.has_gold = False
        self.has_emerald = False
        self.has_sapphire = False
        self.has_ruby = False
        self.has_diamond = False
        self.score = 0
        self.show_letters = show_letters
        self.has_arrow = True

        # Board elements
        self.wumpus_pos = None
        self.bumbus_pos = None
        self.pumnus_pos = None
        self.gold_pos = None
        self.emerald_pos = None
        self.sapphire_pos = None
        self.ruby_pos = None
        self.diamond_pos = None
        self.pit_positions = []
        self.ice_positions = []

        self._generate_world()

    def _generate_world(self):
        """Randomly populates the grid with a Wumpus, Gold, and Pits (20% chance per tile)."""
        all_positions = [[r, c] for r in range(self.grid_size) for c in range(self.grid_size)]
        all_positions.remove([0, 0])  # Safe starting square

        # Place Wumpus
        self.wumpus_pos = random.choice(all_positions)
        all_positions.remove(self.wumpus_pos)

        #Place Bumbus
        self.bumbus_pos = random.choice(all_positions)
        all_positions.remove(self.bumbus_pos)

        #Place Pumnus
        self.pumnus_pos = random.choice(all_positions)
        all_positions.remove(self.pumnus_pos)

        # Place Gold
        self.gold_pos = random.choice(all_positions)
        all_positions.remove(self.gold_pos)

        # Place Emerald
        self.emerald_pos = random.choice(all_positions)
        all_positions.remove(self.emerald_pos)

        # Place Sapphire
        self.sapphire_pos = random.choice(all_positions)
        all_positions.remove(self.sapphire_pos)

        # Place Ruby
        self.ruby_pos = random.choice(all_positions)
        all_positions.remove(self.ruby_pos)

        # Have there be a 50% chance a Diamond is placed on the grid
        if random.random() < 0.5:
            self.diamond_pos = random.choice(all_positions)
            all_positions.remove(self.diamond_pos)

        # Place Pits (Each remaining square has a 10% probability of being a pit)
        for pos in all_positions:
            if pos != self.gold_pos and random.random() < 0.1:
                self.pit_positions.append(pos)
        #place ice block (10% chance of being an ice block)
        for pos in all_positions:
            if pos != self.gold_pos and pos not in self.pit_positions and random.random() < 0.1:
                self.ice_positions.append(pos)

    def _get_neighbors(self, pos):
        """Returns valid adjacent squares (Up, Down, Left, Right)."""
        r, c = pos
        neighbors = [[r - 1, c], [r + 1, c], [r, c - 1], [r, c + 1]]
        return [n for n in neighbors if 0 <= n[0] < self.grid_size and 0 <= n[1] < self.grid_size]



    def get_percepts(self):
        """Returns the sensory indicators for the agent's current position."""
        percepts = []
        if self.agent_pos == self.gold_pos and not self.has_gold:
            percepts.append("Glitter ")
        if self.agent_pos == self.emerald_pos and not self.has_emerald:
            percepts.append("You see something shiny and Green")
        if self.agent_pos == self.sapphire_pos and not self.has_sapphire:
            percepts.append("You see something shiny and Blue")
        if self.agent_pos == self.ruby_pos and not self.has_ruby:
            percepts.append("You see something shiny and Red")
        if self.diamond_pos != None:
            if self.agent_pos == self.diamond_pos and not self.has_diamond:
                percepts.append("You see something Really Shiny")
        if any(n == self.wumpus_pos for n in self._get_neighbors(self.agent_pos)):
            percepts.append("Stench ")
        if any(n == self.pumnus_pos for n in self._get_neighbors(self.agent_pos)):
            percepts.append("You hear Raspy Laughing")
        #warning squares for bumbus, bumbus kill if you stand directly to the left or right of it
        #so warnings are for the squares to the right or left of it
        if self.bumbus_alive and (self.agent_pos == self._offset(self.bumbus_pos, 'left', 2) 
        or self.agent_pos == self._offset(self.bumbus_pos, 'right', 2)):
            percepts.append("Magic crackles in the air")
        #warning percepts for areas above bumbus magic kill zone
        for side in ('left', 'right'):
            kill_zone = self._offset(self.bumbus_pos, side, 1)
            if kill_zone is not None:
                if (self.agent_pos == self._offset(kill_zone, 'up', 1) 
                or self.agent_pos == self._offset(kill_zone, 'down', 1)):
                    percepts.append("Magic crackles in the air")

        #percept for if you are above or below bumbus
        if self.bumbus_alive and (self.agent_pos == self._offset(self.bumbus_pos, 'up', 1)
        or self.agent_pos == self._offset(self.bumbus_pos, 'down',1)):
            percepts.append("You see a figure skulking in the shadows")

        if any(n in self.pit_positions for n in self._get_neighbors(self.agent_pos)):
            percepts.append("Breeze ")
        if any(n in self.ice_positions for n in self._get_neighbors(self.agent_pos)):
            percepts.append("A cold wind blows")
        return percepts if percepts else ["None"]


    

    def _in_bounds(self, pos):
        return 0 <= pos[0] < self.grid_size and 0 <= pos[1] < self.grid_size

    def _offset(self, pos, direction, distance = 1):
        dr, dc = self.OFFSETS[direction]
        new = [pos[0] + dr * distance, pos[1] + dc * distance]
        return new if self._in_bounds(new) else None
    
    def _aim_in_bounds(self, pos):
        return 0 <= pos[0] < self.grid_size and 0 <= pos[1] < self.grid_size

    def aim(self, aimDirection):
        """Puts an aiming marker in the specified direction"""
        if not self.agent_alive:
            return
            
        if self.has_arrow == False:
            print("You don't have an arrow to aim with.")
            return

        self.aiming_pos = self.agent_pos
        dr, dc = self.AIMING[aimDirection]
        new_aim_pos = [self.aiming_pos[0] + dr, self.aiming_pos[1] + dc]

        if not self._in_bounds(new_aim_pos):
            print("You can't aim here, there is a wall.")
            return

        self.aiming_pos = new_aim_pos
        self._check_game_over()

    def move(self, direction):
        """Moves the agent in the specified direction. slides an extra space if step on ice"""
        if not self.agent_alive:
            return

        self.score -= 1  # -1 penalty per action
        dr, dc = self.DIRECTIONS[direction]
        new_pos = [self.agent_pos[0] + dr, self.agent_pos[1] + dc]
        new_aim_pos = [self.agent_pos[0] + dr, self.agent_pos[1] + dc]

        if not self._in_bounds(new_pos):
            print("Bang, you ran into a wall!")
            return

        self.agent_pos = new_pos
        self.aiming_pos = new_aim_pos

        if self.agent_pos == self.pumnus_pos and self.pumnus_around:
            if self.has_diamond == True:
                self.has_diamond = False
                self.diamond_pos = None
                self.score -= 1500
                self.pumnus_around = False
                print("Pumnus stole your Diamond and retreated into the depths of the cave you can't explore.")
            elif self.has_ruby == True:
                self.has_ruby = False
                self.ruby_pos = None
                self.score -= 750
                self.pumnus_around = False
                print("Pumnus stole your Ruby and retreated into the depths of the cave you can't explore.")
            elif self.has_sapphire == True:
                self.has_sapphire = False
                self.sapphire_pos = None
                self.score -= 500
                self.pumnus_around = False
                print("Pumnus stole your Sapphire and retreated into the depths of the cave you can't explore.")
            elif self.has_emerald == True:
                self.has_emerald = False
                self.emerald_pos = None
                self.score -= 250
                self.pumnus_around = False
                print("Pumnus stole your Emerald and retreated into the depths of the cave you can't explore.")
            elif self.has_gold == True:
                self.agent_alive = False
                self.score -= 1000
                print("GAME OVER: Pumnus clawed to death over the gold you had")
            else:
                self.score -= 10
                new_pumnus_move_pos = [self.agent_pos[0] - dr, self.agent_pos[1] - dc]
                new_pumnus_aim_pos = [self.agent_pos[0] - dr, self.agent_pos[1] - dc]
                self.agent_pos = new_pumnus_move_pos
                self.aiming_pos = new_pumnus_aim_pos
                print("Pumnus saw nothing of value on you and forcefully pushes you away.")

        self._check_game_over()
        self.kill_bumbus()

        # Keep sliding while standing on ice (and still alive)
        while self.agent_alive and self.agent_pos in self.ice_positions:
            print("You slipped on ice!")
            slide_pos = [self.agent_pos[0] + dr, self.agent_pos[1] + dc]
            slide_aim_pos = [self.agent_pos[0] + dr, self.agent_pos[1] + dc]

            if not self._in_bounds(slide_pos):
                print("You slid into a wall and stopped.")
                break

            self.agent_pos = slide_pos
            self.aiming_pos = slide_aim_pos

            if self.agent_pos == self.pumnus_pos and self.pumnus_around:
                if self.has_diamond == True:
                    self.has_diamond = False
                    self.diamond_pos = None
                    self.score -= 1500
                    self.pumnus_around = False
                    print("Pumnus stole your Diamond and retreated into the depths of the cave you can't explore.")
                elif self.has_ruby == True:
                    self.has_ruby = False
                    self.ruby_pos = None
                    self.score -= 750
                    self.pumnus_around = False
                    print("Pumnus stole your Ruby and retreated into the depths of the cave you can't explore.")
                elif self.has_sapphire == True:
                    self.has_sapphire = False
                    self.sapphire_pos = None
                    self.score -= 500
                    self.pumnus_around = False
                    print("Pumnus stole your Sapphire and retreated into the depths of the cave you can't explore.")
                elif self.has_emerald == True:
                    self.has_emerald = False
                    self.emerald_pos = None
                    self.score -= 250
                    self.pumnus_around = False
                    print("Pumnus stole your Emerald and retreated into the depths of the cave you can't explore.")
                elif self.has_gold == True:
                    self.agent_alive = False
                    self.score -= 1000
                    print("GAME OVER: Pumnus clawed you to death over the gold you had")
                else:
                    self.score -= 10
                    new_pumnus_move_ice_pos = [self.agent_pos[0] - dr - dr, self.agent_pos[1] - dc - dc]
                    new_pumnus_aim_ice_pos = [self.agent_pos[0] - dr - dr, self.agent_pos[1] - dc - dc]
                    self.agent_pos = new_pumnus_move_ice_pos
                    self.aiming_pos = new_pumnus_aim_ice_pos
                    print("Pumnus saw nothing of value on you and forcefully pushes you away.")

            self._check_game_over()
            self.kill_bumbus()

    def grab(self):
        """Action to pick up the gold if present."""
        if self.agent_pos == self.gold_pos and not self.has_gold:
            self.has_gold = True
            self.score += 1000
            print("You grabbed the Gold!")
        elif self.agent_pos == self.emerald_pos and not self.has_emerald:
            self.has_emerald = True
            self.score += 250
            print("You found an Emerald!")
        elif self.agent_pos == self.sapphire_pos and not self.has_sapphire:
            self.has_sapphire = True
            self.score += 500
            print("You found a Sapphire!")
        elif self.agent_pos == self.ruby_pos and not self.has_ruby:
            self.has_ruby = True
            self.score += 750
            print("You found a Ruby!")
        elif self.agent_pos == self.diamond_pos and not self.has_diamond:
            self.has_diamond = True
            self.score += 1500
            print("WOW! You found a Diamond!")
        else:
            print("There is nothing here to grab.")

    def shoot_arrow(self):
        """Action to shoot arrow in direction that person is aiming at."""
        if self.agent_pos == self.aiming_pos:
            print("You need to aim in a direction first.")
            return
        
        if self.aiming_pos == self.wumpus_pos and self.wumpus_alive:
            self.wumpus_alive = False
            self.has_arrow = False
            self.score += 100
            print("You killed Wumpus!")
        elif self.aiming_pos == self.bumbus_pos and self.bumbus_alive:
            self.bumbus_alive = False
            self.has_arrow = False
            print("You killed bumbus, maybe there was an easier way to that...")
        elif self.aiming_pos == self.pumnus_pos and self.pumnus_around:
            self.agent_alive = False
            self.score -= 1000
            print("GAME OVER: Pumnus dodged your arrow and viciously ran towards you and clawed you to death.")
        else:
            self.has_arrow = False
            self.score -= 25
            print("You hit nothing, and you don't have anymore arrows.")

    def kill_bumbus(self):
        "Kill bumbus if you stand in his square"
        if self.bumbus_alive and self.agent_pos == self.bumbus_pos:
            self.bumbus_alive = False
            self.score += 100
            print("bumbus is annilated by your presence!")

    def _check_game_over(self):
        """Evaluates whether the agent stepped into lethal danger."""
        if self.agent_pos == self.wumpus_pos and self.wumpus_alive:
            self.agent_alive = False
            self.score -= 1000
            print("GAME OVER: You were eaten by the Wumpus!")
        elif self.bumbus_alive and (
            self.agent_pos == self._offset(self.bumbus_pos, 'left', 1)
            or self.agent_pos == self._offset(self.bumbus_pos, 'right', 1)
        ):
            self.agent_alive = False
            self.score -= 1000
            print("GAME OVER: You were obliterated by magical force")
        elif self.agent_pos in self.pit_positions:
            self.agent_alive = False
            self.score -= 1000
            print("GAME OVER: You fell into a bottomless Pit!")

    def display_world(self):
        """Renders the grid from top-down viewpoint."""
        print("\n  --- THE WORLD OF WUMPUS, BUMBUS, & PUMNUS GAME BOARD ---")
        for r in range(self.grid_size - 1, -1, -1):
            row_str = "|"
            for c in range(self.grid_size):
                cell_items = []
                if [r, c] == self.agent_pos:
                    cell_items.append("A")

                if self.show_letters:
                    if [r, c] == self.wumpus_pos and self.wumpus_alive:
                        cell_items.append("W")
                    if [r, c] == self.bumbus_pos and self.bumbus_alive:
                        cell_items.append("B")
                    if [r, c] == self.pumnus_pos and self.pumnus_around:
                        cell_items.append("PN")
                    if [r, c] == self.gold_pos and not self.has_gold:
                       cell_items.append("G")
                    if [r, c] == self.emerald_pos and not self.has_emerald:
                       cell_items.append("E")
                    if [r, c] == self.sapphire_pos and not self.has_sapphire:
                       cell_items.append("S")
                    if [r, c] == self.ruby_pos and not self.has_ruby:
                       cell_items.append("R")
                    if self.diamond_pos != None:
                        if [r, c] == self.diamond_pos and not self.has_diamond:
                            cell_items.append("D")
                    if [r, c] in self.pit_positions:
                        cell_items.append("P")
                    if [r,c] in self.ice_positions:
                        cell_items.append("I")
                if [r,c] == self.aiming_pos and self.aiming_pos != self.agent_pos and self.has_arrow:
                    cell_items.append("*")

                cell_str = "".join(cell_items)
                row_str += f" {cell_str.ljust(3)} |"
            print(row_str)
        print("--------------------------")


# --- Interactive Game Loop ---
if __name__ == "__main__":
    while True:
        choice = input("Show hidden letters for testing y/n: ").strip().lower()
        if choice in ('Y','y','N','n'):
            break
        print("input y or n")
    game = WumpusWorld(show_letters=(choice == 'y'))
    
    print("Welcome to:")
    print(" ")
    print("            THE WORLD OF WUMPUS, BUMBUS, & PUMNUS")
    print(" ")
    print("Controls: W (Up), S (Down), A (Left), D (Right) | G (Grab Treasure) | Q (Quit)")
    print("Aiming Controls: I (Aim Up), K (Aim Down), J (Aim Left), L (Aim Right) | X (Shoot Arrow)")
    print("Grabbing Treasure: When in a room that has something 'glitter' or 'shiny', press 'G' to pick it up.")
    print(" ")
    print("OBSTACLES & MONSTERS")
    print(" ")
    print("  -Pits (P): Bottomless pits that you can fall into which results in a GAME OVER. A breeze means a Pit is in an")
    print("   adjacent room.")
    print("  -Ice Rooms (I): When you walk into an ice room, you will slide into the next room in the direction you are")
    print("   going in. An icy wind means an Ice Room is in an adjacent room.")
    print("  -Wumpus (W): A monster that gives off a 'Stench' in his adjacent rooms and will kill you if you walk into the")
    print("   room he's in. He can be killed with the arrow if you aim where he is at. He is worth 100 points.")
    print("  -Bumbus (B): A monster that has ranged attacks to it's right and left that will kill you with magical force")
    print("   if you step into those areas. Bumbus himself can be killed if you walk into his area or if you use the")
    print("   arrow and aim where he is at (Be wise about this decison, you only have 1 arrow). He is worth 100 points.")
    print("  -Pumnus (PN): A unique monster that behaves differently depending on what you have. If you have any gems, he")
    print("   will steal the most valuable one you have and retreat deeper into the cave, where he's removed from the game")
    print("   board (However, you are also deducted the amount of points that the stolen gem was worth). If you have")
    print("   just the gold, Pumnus will kill you resulting in a 'GAME OVER'. FInally, if you have no treasures at all,")
    print("   Pumnus will push you back to where you were before moving into his room, and you are deducted 10 points.")
    print("   You can not kill Pumnus, and you get no points if he takes one of your gems. It is best to avoid him.")
    print(" ")
    print("TREASURES")
    print(" ")
    print("  -GOLD (G): The main treasue you are trying to find. Being in the same room as the Gold is indicatted")
    print("   by 'glitter'. Worth 1000 points")
    print("  -EMERALD (E): A gem worth 250 points. Being in the same room as the Emerald is indicated")
    print("   by 'something shiny and green'.")
    print("  -SAPPHIRE (S): A gem worth 500 points. Being in the same room as the Sapphire is indicated")
    print("   by 'something shiny and blue'.")
    print("  -RUBY (R): A gem worth 750 points. Being in the same room as the Ruby is indicated")
    print("   by 'something shiny and red'.")
    print("  -DIAMOND (D): A gem worth 1500 points. Being in the same room as the Diamond is indicated")
    print("   by 'something really shiny'. IMPORTANT NOTE: The Diamond only has a 50 percent chance")
    print("   of actually spawning in the cave. So while you may want to explaore the whole cave to")
    print("   see if you can find the Diamond, just be aware of the monsters and obstacles, for your")
    print("   search may be in vain if the Diamond is not even in the cave.")
    print(" ")
    print("MAIN GOAL: Find the gold, and then return to the room that you started in making as few")
    print("moves as possible to not lose too manby points with each move you make. You can also")
    print("collect any gems you find and/or kill any monsters you can for additional points.")
    print(" ")

    while game.agent_alive:
        game.display_world()
        print(f"Current Position: {game.agent_pos}")
        print(f"Sensors perceive: {', '.join(game.get_percepts())}")
        print(f"Current Score: {game.score}")

        action = input("Enter action: ").strip().upper()

        print(" ")

        if action in ['W', 'A', 'S', 'D']:
            game.move(action)
        elif action in ['I', 'J', 'K', 'L']:
            game.aim(action)
        elif action == 'G':
            game.grab()
        elif action == 'X':
            game.shoot_arrow()
        elif action == 'Q':
            print("You safely retired from the cave.")
            break
        else:
            print("Invalid input!")

        if game.has_gold == False and game.agent_pos == [0, 0]:
            game.display_world()
            print(f"You still need to find the Gold")
        elif game.has_gold and game.agent_pos == [0, 0]:
            game.display_world()
            print(f"VICTORY! You escaped back to the start with the Gold! Final Score: {game.score}")
            break

    if not game.agent_alive:
        print(f"FINAL SCORE: {game.score}")
