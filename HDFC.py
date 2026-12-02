"""
welcome to the HDFC bank
1.withdraw
2.deposit
3. check balenc
4. exit
"""

balance = 80000
print ("welcome to the HDFC bank ")
while True:
  
  print ("1.withdraw \n2.deporsit \n3.check banandce \n4.exit" )
  choice = int(input("enter your choice"))
  if (choice == 1):
    withdraw = int(input("Enter Withdraw ammount"))
    if (withdraw>0 and withdraw < balance):
      balance = balance - withdraw
      print("You are amount is secces fully widraw",withdraw)
      print (" your remening amount is  ",balance)
    elif(withdraw>balance):
      print("plz check balance")
    else:
      print("balance is not saficent")
  elif (choice == 2):
    deporsit = int(input("Enter deporsit amount "))  
    balance = balance +deporsit 
    print ("your dioisit ampount is ",deporsit)
    print ("Your corrnt balace is",balance)
  elif (choice == 3):
    print ("your balance is ",balance)
  elif (choice == 4):
    print("thank You")
    break
  else:
    print("balance is not saficen")