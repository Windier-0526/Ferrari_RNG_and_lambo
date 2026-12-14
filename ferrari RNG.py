'''This is the RNG game for Ferrari's agianst an Random generator and user entered inputs'''
# ========================================================================================================================================================
#--importation of the needed imports--
import time
import os
import random
while_condition = True
game_B_condition = True
ferrari_loop_condition = True
calc_loop = True
#--list of all FH4 Ferrari's to pick from
ferrari_cars_FH4_list = [
    "Ferrari 166MM Barchetta", "Ferrari 500 Mondial", "Ferrari 250 Testa Rossa",
    "Ferrari 250 California", "Ferrari 250 GTO", "Ferrari 250 GT Berlinetta Lusso",
    "Ferrari 250LM", "Ferrari #24 Ferrari Spa 330 P4", "Ferrari 365 GTB/4",
    "Ferrari Dino 246 GT", "Ferrari 288 GTO", "Ferrari F40", "Ferrari F40 Competizione",
    "Ferrari 512 TR", "Ferrari F355 Berlinetta", "Ferrari F50", "Ferrari F50 GT",
    "Ferrari 575M Maranello", "Ferrari Enzo Ferrari", "Ferrari 360 Challenge Stradale",
    "Ferrari 430 Scuderia", "Ferrari 458 Italia", "Ferrari 599XX", "Ferrari 599 GTO",
    "Ferrari FF", "Ferrari F12berlinetta", "Ferrari LaFerrari", "Ferrari 458 Speciale",
    "Ferrari California T", "Ferrari FXX K", "Ferrari 488 GTB", "Ferrari F12tdf"
]
''
#--sectret RNG for lambo if lambo is imputted instead of a ferrari
lamborghini_cars_fh4 = [
      "Lamborghini Miura P400",
      "Lamborghini LM 002",
      "Lamborghini Countach LP5000 QV",
      "Lamborghini Diablo SV",
      "Lamborghini Reventón",
      "Lamborghini Murciélago LP 670-4 SV",
      "Lamborghini Gallardo LP 570-4 Superleggera",
      "Lamborghini Sesto Elemento",
      "Lamborghini Aventador LP700-4",
      "Lamborghini Veneno",
      "Lamborghini Urus Concept",
      "Lamborghini Huracán LP 610-4",
      "Lamborghini Centenario LP 770-4",
      "Lamborghini Aventador LP750-4 SV"
]
''

win = 0
loss = 0
win_B = 0
loss_B = 0
# ========================================================================================================================================================
while ferrari_loop_condition == True:
      #--titles for the title screen to work
     
      TITLE_SLIDE_1 = (" ___________  \n"
                       "|    _______| \n"\
                       "|    |______  \n"\
                       "|     ______| \n"\
                       "|    |        \n"\
                       "|    |        \n"\
                       "|    |        \n"\
                       "|____|        \n"\
      ) 

      TITLE_SLIDE_2 = (" ___________    ___________  \n"
                       "|    _______|  |     ______| \n"\
                       "|    |______   |    |        \n"\
                       "|     ______|  |    |______  \n"\
                       "|    |         |     ______| \n"\
                       "|    |         |    |        \n"\
                       "|    |         |    |______  \n"\
                       "|____|         |___________| \n"\
      ) 

      TITLE_SLIDE_3 = (" ___________    ___________    __________    \n"
                       "|    _______|  |     ______|  |    ____  \   \n"\
                       "|    |______   |    |         |   |____|  |  \n"\
                       "|     ______|  |    |______   |         __/  \n"\
                       "|    |         |     ______|  |   |\    \    \n"\
                       "|    |         |    |         |   | \    \   \n"\
                       "|    |         |    |______   |   |  \    \  \n"\
                       "|____|         |___________|  |___|   \____\ \n"\
      )

      TITLE_SLIDE_4 = (" ___________    ___________    __________      __________    \n"
                       "|    _______|  |     ______|  |    ____  \    |    ____  \   \n"\
                       "|    |______   |    |         |   |____|  |   |   |____|  |  \n"\
                       "|     ______|  |    |______   |         __/   |         __/  \n"\
                       "|    |         |     ______|  |   |\    \     |   |\    \    \n"\
                       "|    |         |    |         |   | \    \    |   | \    \   \n"\
                       "|    |         |    |______   |   |  \    \   |   |  \    \  \n"\
                       "|____|         |___________|  |___|   \____\  |___|   \____\ \n"\
      )

      TITLE_SLIDE_5 = (" ___________    ___________    __________      __________            ______        \n"
                       "|    _______|  |     ______|  |    ____  \    |    ____  \          /      \       \n"\
                       "|    |______   |    |         |   |____|  |   |   |____|  |        /   /\   \      \n"\
                       "|     ______|  |    |______   |         __/   |         __/       /   /__\   \     \n"\
                       "|    |         |     ______|  |   |\    \     |   |\    \        /   ______   \    \n"\
                       "|    |         |    |         |   | \    \    |   | \    \      /   /      \   \   \n"\
                       "|    |         |    |______   |   |  \    \   |   |  \    \    /   /        \   \  \n"\
                       "|____|         |___________|  |___|   \____\  |___|   \____\  /___/          \___\ \n"\
      )

      TITLE_SLIDE_6 = (" ___________    ___________    __________      __________            ______          __________    \n"
                       "|    _______|  |     ______|  |    ____  \    |    ____  \          /      \        |    ____  \   \n"\
                       "|    |______   |    |         |   |____|  |   |   |____|  |        /   /\   \       |   |____|  |  \n"\
                       "|     ______|  |    |______   |         __/   |         __/       /   /__\   \      |         __/  \n"\
                       "|    |         |     ______|  |   |\    \     |   |\    \        /   ______   \     |   |\    \    \n"\
                       "|    |         |    |         |   | \    \    |   | \    \      /   /      \   \    |   | \    \   \n"\
                       "|    |         |    |______   |   |  \    \   |   |  \    \    /   /        \   \   |   |  \    \  \n"\
                       "|____|         |___________|  |___|   \____\  |___|   \____\  /___/          \___\  |___|   \____\ \n"\
      )

      TITLE_SLIDE_7 = (" ___________    ___________    __________      __________            ______          __________      _______________  \n" 
                       "|    _______|  |     ______|  |    ____  \    |    ____  \          /      \        |    ____  \    |____       ____| \n"\
                       "|    |______   |    |         |   |____|  |   |   |____|  |        /   /\   \       |   |____|  |        |     |      \n"\
                       "|     ______|  |    |______   |         __/   |         __/       /   /__\   \      |         __/        |     |      \n"\
                       "|    |         |     ______|  |   |\    \     |   |\    \        /   ______   \     |   |\    \          |     |      \n"\
                       "|    |         |    |         |   | \    \    |   | \    \      /   /      \   \    |   | \    \         |     |      \n"\
                       "|    |         |    |______   |   |  \    \   |   |  \    \    /   /        \   \   |   |  \    \    ____|     |____  \n"\
                       "|____|         |___________|  |___|   \____\  |___|   \____\  /___/          \___\  |___|   \____\  |_______________| \n"\
      ) 
      # ========================================================================================================================================================
      calc_loop = True
      #--puts all of the titles into one variable
      main_title_animation = [TITLE_SLIDE_1, TITLE_SLIDE_2, TITLE_SLIDE_3, TITLE_SLIDE_4, TITLE_SLIDE_5, TITLE_SLIDE_6, TITLE_SLIDE_7]
      options = ["RNG guesing game - 1", "score/stats - 2", "Turn off - 3", "Calculator - 4", "Secret codes/commands - 5"]

      #--main title print using a 24 milisecond delay
      
      for i in main_title_animation:
            print(i)
            time.sleep(0.24)
            os.system("cls")
      print (TITLE_SLIDE_7)

      print("--The official FERRARI game--")
      # ========================================================================================================================================================
      #--this area will allow the code to continuosly run:

      while while_condition == True:
            
            print("The options are as followed: ")
            
      #--print the options as a list

            for i in options:
                  print(i)

            choice = int(input("Enter the your choice as the number on the options: "))
      # ========================================================================================================================================================
      #--validation on the choice the user makes

            if choice == 1:
                  validation = input("Are you sure (Y/N): ")
                  
                  #--validating the choice for the game
                  
                  if validation == "Y" or validation == "y":
                        game_condition = True
                        print("the choice of cars are as followed")
                        
                        #--makes the game continuosly run until "end" is inputed as the choice of car
                        # =======================================================================================================================================
                        while game_condition == True:
                              
                              print("Game will start soon")
                              
                              #--clears the screen after every round
                              
                              time.sleep(1)
                              os.system("cls")
                              
                              #--prints the list of the cars used
                              
                              for i in ferrari_cars_FH4_list:
                                    print(i)
                                    
                              #--random.choice to create a random car choice the ai will use
                              
                              games_random_pick = random.choice(ferrari_cars_FH4_list)
                              
                              #--user enters their choice
                              
                              user_random_pick = input("Please enter the car you think is the write answer or 'end' to stop the game: ")
                              
                              #--if the user picks the same as the ai it will go to these lines
                              
                              if user_random_pick == games_random_pick:
                                    print("Well done you guessed right")
                                    win = win + 1
                                    
                              #--allows the user to go back to the main screen with no other items in the terminal
                              
                              if user_random_pick == "end":
                                    os.system("cls")
                                    break

                              #--sectret code
                              if (user_random_pick == "Lambo" 
                                  or user_random_pick == "lambo" 
                                  or user_random_pick == "Lamborghini"
                                  or user_random_pick == "lamborghini"):
                                    
                                    print("GET OUT")
                                    while_condition = False
                                    break

                              #--used if the user enters anyhting other than "end" and the correct car
                              
                              else:
                                    print("bad luck you lost")
                                    loss = loss + 1 
      # ======================================================================================================================================================== 
            #--Choice 2 same as choice 1 but to another area
            
            if choice == 2:
                  os.system("cls")
                  #--prints the wins and losses the user has along with there WLR (win / loss ratio)
                  print("Your have won:", win, "amount and lost", loss)
                  if win != 0 and loss != 0:
                        WLR = win/loss
                        print("Your win rate is ", WLR, "per time you lose")
                  else:
                        print("Couldn't calc the Ratio")
                  time.sleep(5)
                  os.system("cls")
            #--if choice 3 entered program stops
      # ========================================================================================================================================================   
            if choice == 3:
                  print("Goodbye")
                  game_B_condition = False
                  ferrari_loop_condition = False
                  time.sleep(0.5)
                  os.system("cls")
                  break
            # if choice 4 is entered the code goes to the Horsepower to weight ratio:
      # ========================================================================================================================================================
            if choice == 4:
                  #--to keep looping over and over
                  while calc_loop == True:
                        os.system("cls")
                        print("You have entered the HorsePower (HP) by the Weight ratio of the car calc, print 3442 for the HP and 1221 for the Weight to end")
                        hp_value = int(input("Enter the HorsePower (HP): "))
                        weight_value = int(input("Enter the Weight (KG): "))
                        hp_kg = hp_value / weight_value
                        print("The ratio is:", hp_kg)
                        repeat = input("Do you wish to repeat (Y/N)")
                        if repeat == "N" or repeat == "n":
                              print("cancerling calc")
                              time.sleep(1)
                              os.system("cls")
                              break
                        time.sleep(0.75)
      # ========================================================================================================================================================
      #--if choice 5 entered program gives the list of secrets
      # ======================================================================================================================================================== 
            if choice == 5:
                  os.system("cls")
                  print("the secret codes are:" \
                  "lambo inisde the game will go to the lambo RNG" )
                  time.sleep(5)
                  os.system("cls")
      # ========================================================================================================================================================
      #--secret lambo RNG--will not run back to the Ferrari RNG without losing all progress by ending the program
      while game_B_condition == True:
                              
                              print("Game will start soon")
                              
                              #--clears the screen after every round
                              
                              time.sleep(1)
                              os.system("cls")
                              
                              #--prints the list of the cars used
                              
                              for i in lamborghini_cars_fh4:
                                    print(i)
                                    
                              #--random.choice to create a random car choice the ai will use
                              
                              games_random_pick = random.choice(lamborghini_cars_fh4)
                              
                              #--user enters their choice
                              
                              user_random_pick = input("Please enter the car you think is the write answer or stop the program running to get back: ")
                              
                              #--if the user picks the same as the ai it will go to these lines
                              
                              if user_random_pick == games_random_pick:
                                    print("Well done you guessed right")
                                    win_B = win_B + 1
                              #--allows the user to go back to the main screen with no other items in the terminal
                              
                              if user_random_pick == "end":
                                    os.system("cls")
                                    break

                              #--sectret code--to get back
                              if user_random_pick == "ferrari" or user_random_pick == "Ferrari":
                                    game_B_condition = False
                                    while_condition = True
                                    print("GET OUT, end the code if you like Ferrari so much")
                                    
                              #--the los for lambo
                              else:
                                    print("bad luck you lost")
                                    loss_B = loss_B + 1 
      # ========================================================================================================================================================                        