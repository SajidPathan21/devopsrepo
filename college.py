"""
which course you want to take
1. Computer Science
2. civil
3. BMNS


1= computer Scrince (CET or JEE) or (Deploma)
2 = Civil (PCMCET or JEE) or (Deploma)
3 = BMNS (PCBCET or NEET)
"""
print("Welcome to Our college")
print ("1= Computer Scince \n2= Civil \n3= BMNS")
choice = str(input("which course you want to Comtake"))
if (choice == "Computer scince"):
  #("which Exam you have done ")
  print("0= CET \n5= JEE")
  Exam = (input("which Exam you have done "))
  
  if (Exam == 0 ):
    persentage = float(input("Enter your Persentage"))
    if(persentage > 40 and persentage < 100 ):
      print ("Your Elegibal of Computer Scince")
    elif (persentage < 40 ):
      print ("Sorry Try Next Time")
    else :
      print("Invalid persentage")
  elif ("JEE" == 5):
    persentage = float(input("Enter your Persentage"))
    if (persentage > 40 and persentage < 100 ):
      print ("Your Elegibal of Computer Scince")
    elif (persentage < 40 ):
      print ("Sorry Try Next Time")
    else :
      print("Invalid persentage")
else:
    print("Invalid choice")