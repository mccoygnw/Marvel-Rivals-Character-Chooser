import random

# list = [1,2]
#
# print(list[random.randint(0, len(list) - 1)]) # just using this as a reference for when
#                                                 the final print is made

marvel_rivals = [
"Adam Warlock","Angela","Black Cat","Black Panther",
"Black Widow","Blade","Captain America","Cloak & Dagger","Cyclops","Daredevil","Deadpool","Devil Dinosaur",
"Doctor Strange","Elsa Bloodstone","Emma Frost","Gambit","Groot","Hawkeye","Hela","Hulk","Human Torch",
"Invisible Woman","Iron Fist","Iron Man","Jeff the Land Shark","Loki","Luna Snow","Magik",
"Magneto","Mantis","Mister Fantastic","Moon Knight","Namor","Peni Parker","Phoenix","Psylocke",
"The Punisher","Rocket Raccoon","Rogue","Scarlet Witch","Spider-Man","Squirrel Girl","Star-Lord",
"Storm","The Thing","Thor","Ultron","Venom","White Fox","Winter Soldier","Wolverine"]

players = []

def enter_players():
    players.clear()            #This clears the list for when the function is called again if you want to
    #                          # refresh the list of players.
    print("Enter up to 5 names, if you are finished entering names, leave blank then hit enter:")
    for player in range(1,6):
        new_player = input("")
        if new_player == "" or new_player == " ":
            break
        else:
            players.append(new_player)

def choose_rival():
    rivals = marvel_rivals[:] # This makes a duplicate list that only exists in the function
                              # this way I can make this work for multiple games when I have a choose game function
    for player in players:
        random_value = random.randint(0,len(rivals)-1)
        print(f"{player}: {rivals[random_value]}")
        rivals.pop(random_value)
    # print(f"remaining characters: {len(rivals)}") # Another DEBUG

enter_players()

while True:
    print("\n" * 5)
    choose_rival()
    user_choice = input("1 to re-enter players, leave blank to reroll, e to exit.")

    if user_choice == "1":
        enter_players()
    elif user_choice == "e":
        break



