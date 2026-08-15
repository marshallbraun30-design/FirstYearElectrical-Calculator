"""
Marshall's ENG 1450 Math calculator 

Purpose
-simplify calculations for me so im able to just plug in the numbers 
 then get an answer back and keep building 

How will i input data
-step 1, input calculation type eg, find amplitude, find voltage (use DEF for all the types)

-step 2, input data on the calculation 

Issues i may face
-Id like it to be easy to use(Vickie could use it), so it needs to be able 
 to input large scale problems. not find values and follow the chain till it works.

"""


#Basics singleunit problems | Voltage,Current,Power,Resistence |
def Current():
    print("// Current Calculator")
    print("// If you dont have a value for this Category input NONE //") #Housekeeeping message15
    cat=["voltage","Resistence","Power"] #Categories to cycle through while getting values
    lib=[] #library used to store values for calculation 
    i=0  #Number im going to use to check what value it is | 0=Volt , 1=Resis , 2=Power |
    while i!=3:
        print("{} Catagory".format(cat[i])) #Let uer know what value theyre inputing for
        
        value=str(input("What is your Value? ")) 
        lib.append(value)
        i+=1
    
    Volt=lib[0]
    Resis=lib[1]
    Power=lib[2]


    valid=True

    while valid:
        if Volt!="None" and Resis!="None":
            Volt=float(lib[0])
            Resis=float(lib[1])
            Ans= Volt/Resis
            print("The current is {}".format(Ans))
            valid=False
        
        elif Volt!="None" and Power!="None":
            Volt=float(lib[0])
            Power=float(lib[2])
            Ans= Power/Volt
            print("The current is {}".format(Ans))
            valid=False
        
        elif Resis!="None" and Power!="None":
            Resis=float(lib[1])
            Power=float(lib[2])
            Ans= (Power/Resis)**0.5
            print("The current is {}".format(Ans))
            valid=False

        else:
            print("you dont have enough data to do the calculation")
            valid=False
    return 
  
def Voltage():
    print("// Voltage Calculator")
    print("// If you dont have a value for this Category input NONE //") #Housekeeeping message15
    cat=["Current","Resistence","Power"] #Categories to cycle through while getting values
    lib=[] #library used to store values for calculation 
    i=0  #Number im going to use to check what value it is | 0=Volt , 1=Resis , 2=Power |
    while i!=3:
        print("{} Catagory".format(cat[i])) #Let uer know what value theyre inputing for
        
        value=str(input("What is your Value? ")) 
        lib.append(value)
        i+=1
    
    Curr=lib[0]
    Resis=lib[1]
    Power=lib[2]


    valid=True

    while valid:
        if Curr!="None" and Resis!="None":
            Curr=float(lib[0])
            Resis=float(lib[1])
            Ans= Curr*Resis
            print("The Voltage is {}".format(Ans))
            valid=False
        
        elif Curr != "None" and Power != "None":
            Curr = float(lib[0])
            Power = float(lib[2])
            Ans = Power / Curr
            print("The Voltage is {}".format(Ans))
            valid = False
        
        elif Resis!="None" and Power!="None":
            Resis=float(lib[1])
            Power=float(lib[2])
            Ans= (Resis * Power)**0.5
            print("The Voltage is {}".format(Ans))
            valid=False

        else:
            print("you dont have enough data to do the calculation")
            valid=False
    return 

def Power():
    print("// Power Calculator")
    print("// If you dont have a value for this Category input NONE //") #Housekeeeping message15
    cat = ["voltage","Resistence","Current"] #Categories to cycle through while getting values
    lib = [] #library used to store values for calculation 
    i=0  #Number im going to use to check what value it is | 0=Volt , 1=Resis , 2=Power |
    while i != 3:
        print("{} Catagory".format(cat[i])) #Let uer know what value theyre inputing for
        
        value=str(input("What is your Value? ")) 
        lib.append(value)
        i+=1
    
    Volt=lib[0]
    Resis=lib[1]
    Curr=lib[2]


    valid=True

    while valid:
        if Volt!="None" and Resis!="None":
            Volt = float(lib[0])
            Resis = float(lib[1])
            Ans = (Volt**2)/Resis
            print("The Power is {}".format(Ans))
            valid = False
        
        elif Volt != "None" and Curr != "None":
            Volt = float(lib[0])
            Curr = float(lib[2])
            Ans = Volt * Curr
            print("The Power is {}".format(Ans))
            valid = False
        
        elif Resis != "None" and Curr != "None":
            Resis = float(lib[1])
            Curr = float(lib[2])
            Ans = (Curr**2)*Resis
            print("The Power is {}".format(Ans))
            valid = False

        else:
            print("you dont have enough data to do the calculation")
            valid=False
    return 

def Resistence():
    print("// Resistence Calculator")
    print("// If you dont have a value for this Category input NONE //") #Housekeeeping message15
    cat = ["voltage","Current","Power"] #Categories to cycle through while getting values
    lib = [] #library used to store values for calculation 
    i = 0  #Number im going to use to check what value it is | 0=Volt , 1=Resis , 2=Power |
    while i != 3:
        print("{} Catagory".format(cat[i])) #Let uer know what value theyre inputing for
        
        value=str(input("What is your Value? ")) 
        lib.append(value)
        i+=1
    
    Volt=lib[0]
    Curr=lib[1]
    Power=lib[2]


    valid=True

    while valid:
        if Volt != "None" and Curr != "None":
            Volt=float(lib[0])
            Curr=float(lib[1])
            Ans= Volt / Curr
            print("The Resistence is {}".format(Ans))
            valid=False
        
        elif Volt!="None" and Power!="None":
            Volt=float(lib[0])
            Power=float(lib[2])
            Ans= (Volt**2) / Power
            print("The Resistence is {}".format(Ans))
            valid=False
        
        elif Curr!="None" and Power!="None":
            Curr=float(lib[1])
            Power=float(lib[2])
            Ans= Power / (Curr**2)
            print("The Resistence is {}".format(Ans))
            valid=False

        else:
            print("you dont have enough data to do the calculation")
            valid=False
    return       

#Basic resistence type problems 
def SeriesResistors():
    num=int(input("How many resistors are in this series? :"))
    Resis=0
    for i in range(1,num+1):
        Add = int(input("How much resistence does resistor #{} have? :".format(i)))
        Resis += Add
    print("The resistence in this series is {} OHMs".format(Resis))
    return Resis

def ParallelResistors(): ###########Finish this boyy
    num=int(input("How many parallel resistors are there? :"))
    return
#Current and Voltage division problems?
def CurrentDivision():

    return

def VoltageDivision():
    print("Firstly we need to know the series Resistance")
    x=SeriesResistors()
    source=int(input("What is your voltage source value? :"))
    goal=int(input("What is the strength of the target resistor? :"))
    volt=(goal/x)*source
    print("The voltage at this resistor is {} volts".format(volt))

    return



def main():
    print("Welcome to my lovely Calculator :)")
    print("Here is your following options\n1: Single Element problems\n2: Series and Parallel resistor problems\n3: Current and Voltage division Problems")
    travel=int(input("Which of the following would you like to access? :"))

    if travel==1:
        print("Which of the following are you solving for?\n1: Voltage\n2: Current\n3: Power\n4: Resistence")
        NumOne=int(input("Please type the integer you want to access :"))
        if NumOne == 1:
            Voltage()
        elif NumOne == 2:
            Current()
        elif NumOne == 3:
            Power()
        elif NumOne == 4:
            Resistence()
    elif travel==2:
        NumTwo=int(input("Which of the following Problem types are you doing?\n1: Series\n2: Parallel"))
        if NumTwo==1:
            SeriesResistors()
        elif NumTwo==2:
            ParallelResistors()
    elif travel==3:
        NumThree=int(input("Which problem type are you doing?\n1: Voltage division\n2: Current division "))
        if NumThree==1:
            VoltageDivision()
        elif NumThree==2:
            CurrentDivision()

        



main()