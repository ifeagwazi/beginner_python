name = input("Enter the name of your car: ")
need = input("Access instructions by entering 'help': ")
if need == "help" or need == "Help" or need =="HELP":
    print("start - to start the car")
    print("stop - to stop the car")
    print("end - to quit")
else:
    print("I do not understand...")
next_move = input("")
while need:
    if next_move == "stop" or next_move == "Stop" or next_move == "STOP":
        print(name + " has stopped!")
        sec_next_move = input("")
        if sec_next_move == next_move:
            print(name + " has already stopped!")
            next_move = input("")
    if next_move == "start" or next_move == "Start" or next_move == "START":
        print(name + " is moving!")
        sec_next_move = input("")
        if sec_next_move == next_move:
            print(name + " is already on the move!")
            next_move = input("")
    if next_move == "end" or next_move == "End" or next_move == "END":
        print("Game ended.")
        print("Thanks for playing!")
        break
