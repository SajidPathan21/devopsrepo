"""
print("Welcome to Our college")
print(" All the courses are available in our college")
input("which branch you want to take")
1.JEE 
2. NEET
3. Diploma 

if JEE(CSE, ENTC ,  Electrical, )
    CSE (pacentage > 80) and  Electrical (Percentage > 60) and ENTC (Percentage > 60) 
if NEET (BUMS, BAMS, BHMS, BDS, MBBS)
    BMNS (Min 50% in NEET) 
if Diploma (Engineering, Medical, Pharmacy, Nursing, Agriculture)


"""

print ("Welcome to Our college")
print ("avelebale banches:\n 1. JEE \n 2. NEET \n 3. Diploma")

Branch = str(input("which branch you want to take"))
if (Branch == "JEE" or Branch == "jee"):
  print ("1. CSE \n2. Electrical \n3. ENTC")
  Course = str(input("which course you want to take"))
  if (Course == "CSE" or Course == "cse"):
    percentage = float(input("Enter your JEE percentage"))
    if (percentage > 80 and percentage < 100):
      print ("You are elegibal for CSE")
    elif (percentage < 80):
      print ("Sorry Try Next Time")
    else:
      print("Invalid percentage")
  elif (Course == "Electrical" or Course == "electrical "):
      percentage = float(input("Enter your JEE percentage"))
      if (percentage > 68 and percentage < 100):
        print ("You are elegibal for Electrical ")
      elif (percentage < 68):
        print ("Sorry Try Next Time")
      else:
        print("Invalid percentage")
  elif (Course == "ENTC" or Course == "entc"):
      percentage = float(input("Enter your JEE percentage"))
      if (percentage > 70 and percentage < 100):
        print ("You are elegibal for ENTC ")
      elif (percentage < 70):
        print ("Sorry Try Next Time")
      else:
        print("Invalid percentage")
  else:
    print("We have only CSE, ENTC ,  Electrical branch ")
elif (Branch == "NEET" or Branch == "neet"):
  print (" \1. BUMS,\2.  BAMS,\3.  BHMS,\4.  BDS,\5.  \6. MBBS")
  Course = str(input("which course you want to take"))
  if (Course == "MBBS" or Course == "mbbs"):
    percentage = float(input("Enter your NEET percentage"))
    if (percentage > 95 and percentage < 100):
      print ("You are elegibal for MBBS")
    elif (percentage < 95):
      print ("Sorry Try Next Time")
    else:
      print("Invalid percentage")
  elif (Course == "BUMS" or Course == "bums"):
    percentage = float(input("Enter your NEET percentage"))
    if (percentage > 50 and percentage < 100):
      print ("You are elegibal for BUMS")
    elif (percentage < 50):
      print ("Sorry Try Next Time")
    else:
      print("Invalid percentage")
  elif (Course == "BAMS" or Course == "bams"):
    percentage = float(input("Enter your NEET percentage"))
    if (percentage > 85 and percentage < 100):
      print ("You are elegibal for BAMS")
    elif (percentage < 85):
      print ("Sorry Try Next Time")
    else:
      print("Invalid percentage")
  elif (Course == "BHMS" or Course == "bhms"):
    percentage = float(input("Enter your NEET percentage"))
    if (percentage > 60 and percentage < 100):
      print ("You are elegibal for BHMS")
    elif (percentage < 69):
      print ("Sorry Try Next Time")
    else:
      print("Invalid percentage")
  elif (Course == "BDS" or Course == "bds"):
    percentage = float(input("Enter your NEET percentage"))
    if (percentage > 70 and percentage < 100):
      print ("You are elegibal for BDS")
    elif (percentage < 70):
      print ("Sorry Try Next Time")
    else:
      print("Invalid percentage")
  else:
      print("We have only MBBS, BAMS, BUMS, BHMS, BDS")
elif (Branch == "Diploma" or Branch == "diploma"):
  print ("\1.Engineering,\2. Medical,\3. Pharmacy,\4. Nursing,\5. Agriculture")
  Course = str(input("which course you want to take"))
  if (Course == "Engineering" or Course == "engineering"):
    percentage = float(input("Enter your 10th percentage"))
    if (percentage > 80 and percentage < 100):
      print ("You are elegibal for Engineering")
    elif (percentage < 80):
      print ("Sorry Try Next Time")
    else:
      print("Invalid percentage")
  elif (Course == "DFARMA" or Course == "DFARMA"):
    percentage = float(input("Enter your 10th percentage"))
    if (percentage > 50 and percentage < 100):
      print ("You are elegibal for DFARAMA")
    elif (percentage < 50):
      print ("Sorry Try Next Time")
    else:
      print("Invalid percentage")
  elif (Course == "NURSING" or Course == "nursig"):
    percentage = float(input("Enter your 10th percentage"))
    if (percentage > 65 and percentage < 100):
      print ("You are elegibal for Narsing")
    elif (percentage < 65):
      print ("Sorry Try Next Time")
    else:
      print("Invalid percentage")
  elif (Course == "AGRICULTURE" or Course == "Agriculture"):
    percentage = float(input("Enter your 10th percentage"))
    if (percentage > 50 and percentage < 100):
      print ("You are elegibal for Agriculture")
    elif (percentage < 50):
      print ("Sorry Try Next Time")
    else:
      print("Invalid percentage")  
  
  