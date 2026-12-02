Should just be able to run with: <br>
python3 WumpusEdit.py <br>
in the command line<br>
This is an edit to the Wumpus World game with new features added. At the moment there are two additions planned to be made. <br>
One is an ice block that slides you an additional tile forwards. If you step up into an ice block you will go up two spaces. Same with any of the other directions. <br>
The second is a new monster named Bumbus. Bumbus is different from Wumpus in the fact he doesn't kill you if you step on his square. No, instead he can only kill you if you stand on his direct flanks (right or left) if you manage to get to his exact space then Bumbus will die instead.

Controls: W (Up), S (Down), A (Left), D (Right) | G (Grab Treasure) | Q (Quit)
Aiming Controls: I (Aim Up), K (Aim Down), J (Aim Left), L (Aim Right) | X (Shoot Arrow)
Grabbing Treasure: When in a room that has something 'glitter' or 'shiny', press 'G' to pick it up.
 
OBSTACLES & MONSTERS
 
  -Pits (P): Bottomless pits that you can fall into which results in a GAME OVER. A breeze means a Pit is in an
   adjacent room.<br>
  -Ice Rooms (I): When you walk into an ice room, you will slide into the next room in the direction you are
   going in. An icy wind means an Ice Room is in an adjacent room.<br>
  -Wumpus (W): A monster that gives off a 'Stench' in his adjacent rooms and will kill you if you walk into the
   room he's in. He can be killed with the arrow if you aim where he is at. He is worth 100 points.<br>
  -Bumbus (B): A monster that has ranged attacks to it's right and left that will kill you with magical force
   if you step into those areas. Bumbus himself can be killed if you walk into his area or if you use the
   arrow and aim where he is at (Be wise about this decison, you only have 1 arrow). He is worth 100 points.<br>
  -Pumnus (PN): A unique monster that behaves differently depending on what you have. If you have any gems, he
   will steal the most valuable one you have and retreat deeper into the cave, where he's removed from the game
   board (However, you are also deducted the amount of points that the stolen gem was worth). If you have
   just the gold, Pumnus will kill you resulting in a 'GAME OVER'. FInally, if you have no treasures at all,
   Pumnus will push you back to where you were before moving into his room, and you are deducted 10 points.
   You can not kill Pumnus, and you get no points if he takes one of your gems. It is best to avoid him.
 
TREASURES
 
  -GOLD (G): The main treasue you are trying to find. Being in the same room as the Gold is indicatted
   by 'glitter'. Worth 1000 points<br>
  -EMERALD (E): A gem worth 250 points. Being in the same room as the Emerald is indicated
   by 'something shiny and green'.<br>
  -SAPPHIRE (S): A gem worth 500 points. Being in the same room as the Sapphire is indicated
   by 'something shiny and blue'.<br>
  -RUBY (R): A gem worth 750 points. Being in the same room as the Ruby is indicated
   by 'something shiny and red'.<br>
  -DIAMOND (D): A gem worth 1500 points. Being in the same room as the Diamond is indicated
   by 'something really shiny'. IMPORTANT NOTE: The Diamond only has a 50 percent chance
   of actually spawning in the cave. So while you may want to explaore the whole cave to
   see if you can find the Diamond, just be aware of the monsters and obstacles, for your
  search may be in vain if the Diamond is not even in the cave.
 
MAIN GOAL: Find the gold, and then return to the room that you started in making as few
moves as possible to not lose too manby points with each move you make. You can also
collect any gems you find and/or kill any monsters you can for additional points.
