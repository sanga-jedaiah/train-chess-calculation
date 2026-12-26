mysolution = ["Nd6+", "Nxc8"]
oppsolution1 = ["Kf8", "Kg8"]
print("White to move, 2 moves")
print("Level: Beginner")
print("FEN: 2r5/1p3kpp/5n2/p1q1pN2/8/5Q1P/1P3PP1/3R2K1 w - - 0 1")
move1 = input("Your first move: 1. ").strip()
oppmove1 = input("Opponent's response: ..1. ").strip()
move2 = input("Your second move: 2. ").strip()
#oppmove2 = input("Opponent's response: ..2. ").strip() #won't be used cus this is just a 2 move puzzle
#move3 = input("Your third move: 3. ").strip() # wont be used cus this is just a 2 move puzzle

usermoves = [move1, move2]
if usermoves[0] == mysolution[0]:
    if oppmove1 in oppsolution1: 
        if usermoves[1] == mysolution[1]:
            print(f"Puzzle Solved! \n1.) {move1}  {oppmove1}\n2.) {move2}")
        elif usermoves[1] != mysolution[1]:
            print(f"Off-track at move 2: {move2}?")
    elif oppmove1 not in oppsolution1:
        print(f"Off-track from Opponent's Response: {oppmove1}?")
elif usermoves[0] != mysolution[0]: 
    print(f"Off-track from move 1: {move1}?")



#Idea to upgrade this: add 'possible moves for opponent'. basically, you also have to put the notation of opponent's response before you put in your second move.
# now for most beginner puzzles, if for example you gave a fork with check, the opponent's response can both be Kg8 or Kf8 and it doesn't matter as long as ur move was right
# so we have to add a 'possible responses' the opponent can make where the evaluation for the move is just about the same or acceptable 
# in the future i will also be doing something similar for if our user made an alternative to the correct move or there are 2 correct moves 

# for future me: once you learn loops you can loop this process until user can get puzzle right
   

