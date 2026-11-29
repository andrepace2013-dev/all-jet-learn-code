
while True:
	print(" Press 1 to make the program say whatever you want 50 times. \n Press 1 to make the program have a mental breakdown. \n Press 3 to end the program.") 

	user=int(input("Which would you like to use?			"))
	if user==1:
		spam=input("What word would you like to be spammed 50 times?			")
		for i in range(50):

			print(spam)
	elif user==2:
		print("I am totally having realy big metal break down")
		print("woooooooooooooooooo\nweeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeez\nwaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa")
	else:
		print("Invalid Input")