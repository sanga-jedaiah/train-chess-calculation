oppsolution1 = ("Kf8", "Kg8")
mysolution = [("Nd6+",), (oppsolution1), ("Nxc8",)]
solved = False
tries = 0
maxtries = 3
print("White to move, 2 moves")
print("Level: Beginner")
print("FEN: 2r5/1p3kpp/5n2/p1q1pN2/8/5Q1P/1P3PP1/3R2K1 w - - 0 1")

while not solved and tries < maxtries:
    move1 = input("Your first move: 1. ").strip()
    while len(move1) == 0: 
        print('Please enter a move.')
        move1 = input("Your first move: 1. ").strip()
    oppmove1 = input("Opponent's response: ..1. ").strip()
    while len(oppmove1) == 0: 
        print('Please enter a move.')
        oppmove1 = input("Opponent's response: ..1. ").strip()
    move2 = input("Your second move: 2. ").strip()
    while len(move2) == 0:
        print('Please enter a move.')
        move2 = input("Your second move: 2. ").strip()
    moves = [move1, oppmove1, move2] 
    movecounter = [ "1.)", "1.)", "2.)" ]
    print(f"Your line: \n1.) {move1} {oppmove1} \n2.) {move2}")
    choice = input("Submit or Redo?: ").strip().lower()
    while choice not in ("submit", "redo"):
        print("Please enter either 'Submit' or 'Redo'.")
        choice = input("Submit or Redo?: ").strip().lower()
    if choice == 'redo':
        continue
    elif choice == 'submit':
        for i in range(len(moves)):
            if moves[i] in mysolution[i]:
                continue
            else:
                print(f"Mismatch at {movecounter[i]} {moves[i]}")
                tries += 1
                if tries < maxtries: 
                    print(f"{tries} out of {maxtries} tries used")
                break
        else:
            print(f"Puzzle Solved!\n1.) {move1} {oppmove1}\n2.) {move2}")
            tries += 1
            print(f"{tries} out of {maxtries} tries used")
            solved = True #this part of for loops and indentations within this if statement and within this big while loop and a lot of other loops really took me some time. i got confused a lot until i finally came up with this decision

if tries == maxtries and not solved:
    print(f"All {maxtries} tries have been used up. Better luck next time!")
if tries == maxtries and solved:
    print("Clutch!") 
    
        
                
        
    
    