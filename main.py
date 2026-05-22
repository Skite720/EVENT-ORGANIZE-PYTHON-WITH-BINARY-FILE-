# -*- coding: utf-8 -*-
"""

"""
import pickle
import os
from event import Event
from customer import Customer


custlst = []  
eventlst = []   

def savecust():
    fw = open("cust.dat", "wb") 
    pickle.dump(custlst,fw)   
    fw.close()                    


def loadcust():    
    if os.path.exists("cust.dat"):  
        fr = open("cust.dat", "rb") 
        global custlst
        custlst = pickle.load(fr)  
        fr.close()                     


def saveevnt():
    fw = open("evnt.dat", "wb") 
    pickle.dump(eventlst,fw) 
    fw.close()                

def loadevnt():
    
    if os.path.exists("evnt.dat"):  
        
        fr = open("evnt.dat", "rb") 
        global eventlst
        eventlst = pickle.load(fr)      
        fr.close()                      

def main():
    
    loadcust()   
    loadevnt()      
    
    while(True):
        
           
        print("1. Create New Customer Record")
        print("2. Create New Event Record")
        print("3. Make Reservation")
        print("4. Cancel Reservation")
        print("5. Show Summary of Event")
        print("6. Report Customer Reservations")
        print("7. Show Customer List for Event")
        print("8. Quit")
        print()
        
        
        choice = int(input("Enter Your choice (1-8) : " ))
        
        if choice == 1:
            
            
            
            while(True):
                
                refcode = input("Enter Reference Code (5 digit number only) : ")
                if(len(refcode)< 5 or len(refcode)> 5): 
                    print("Reference code should be a 5 digit number only!!!") 
                    print()
                else:
                    try:
                        refcode = int(refcode)   
                    except ValueError:
                        print("Reference code should be 5 digit number only !!! ")
                    else:
                        break
            
            while(True):
                
                cname = input("Enter Customer Name : ")
                f = True
                for c in cname:
                    if c.isalpha() or c == ' ':
                        break
                    else:
                        print("Customer Name should only be alphabets and space !!!")
                        f = False
                        break
                print()
                if f == True:
                    break
                else:
                    continue
            
            while(True):
                
                eml = input("Enter Email Address : ")
                 
                if "@" in eml:  
                    break
                else:
                    print("Email address is not correct !!")
                    print()
            
            while(True):
                
                ctype = input("Enter Customer Type (Adult or Child) : ")
                
                ctype = ctype.lower()
                
                if ctype == "adult" or ctype == "child":
                    break
                else:
                    print("Customer type can be only Adult or Child !!!")
                    print
            
            cusobj = Customer(refcode,cname,eml,ctype)  
            
            custlst.append(cusobj)  
            savecust()   
            print("Customer Record saved !!")
            print()
        
        elif choice == 2:
           
            evtid = input("Enter Event ID : ")
            evtname = input("Enter Event Name : ")
            evtplc = input("Enter Place for Event : " )
            evtdt = input("Enter Date of Event (mm/dd/yyyy) : ")
            evttm = input("Enter Time of Event (hh:mm:ss) : ")
            evtnost = int(input("Enter Number of Seats for Event : "))
            
            evobj = Event(evtid,evtname,evtplc,evtdt, evttm,evtnost) 
            eventlst.append(evobj) 
            saveevnt()  
            print("Event record saved !!")
            print()
        
        elif choice == 3 :
            
            
            evtid = input("Enter Event ID : ")
            f1 = False
            
            cnt = len(eventlst)  
            
            for i in range(cnt): 
                
                if eventlst[i].eventid == evtid: 
                    f1 = True
                    
                    cnt1 = len(custlst) 
                    
                    refcode = int(input("Input Reference Code : ")) 
                    f2 = False
                    
                    for j in range(cnt1): 
                        
                        if int(custlst[j].refcode) == refcode: 
                            f2 = True
                            eventlst[i].makereservation(custlst[j]) 
                            saveevnt() 
                            print("Customer Reservation Done !!!")
                            break
                    
                    if f2 == False:
                        print("Customer Reference code does not exist !!!")
                    
                    break
            
            if f1 == False:
                print("Event ID does not exist !!!")
            
            print()
        
        elif  choice == 4:
            evtid = input("Enter Event ID : ")
            f1 = False
            
            cnt = len(eventlst) 
            
            for i in range(cnt): 
                
                if eventlst[i].eventid == evtid: 
                    
                    f1 = True
                    cnt1 = len(eventlst[i].custlist) 
                    
                    refcode = int(input("Input Customer Reference Code : ")) 
                    
                    f2 = False
                    
                    for j in range(cnt1): 
                        
                        if int(eventlst[i].custlist[j].refcode) == refcode: 
                            f2 = True
                            eventlst[i].cancelreservation(eventlst[i].custlist[j]) 
                            print("Cancellation of  reservation done !!!")
                            break
                    
                    if f2 == False:
                        print("Customer does not exist !!!")
                    
                    break
            
            if f1 == False:
                print("Event ID does not exist !!!")
            
            print()            
        elif choice == 5:
            evtid = input("Enter Event ID : ")
            f1 = False
            
            cnt = len(eventlst) 
            
            for i in range(cnt): 
                
                if eventlst[i].eventid == evtid: 
                    print("Event Code                 : %s " % (eventlst[i].geteventid()))
                    print("Event Name                 : %s " % (eventlst[i].geteventname()))
                    print("Event Place                : %s " % (eventlst[i].geteventplace()))
                    print("Event Date                 : %s " % (eventlst[i].geteventdt()))
                    print("Event Time                 : %s " % (eventlst[i].geteventtim()))
                    print("Number of Seats            : %d " % (eventlst[i].getnoseat()))
                    print("Number of Booked Seats     : %d " % (eventlst[i].getbookedseat()))
                    print("Number of Available Seats  : %d " % (eventlst[i].getavailseat()))
                    print()
                    f1 = True
                    break 
            
            if f1 == False:
                print("Event ID does not exist !!! ")
            
            print()
        
        elif choice == 6:
            
            refcode = int(input("Input Customer Reference code  : "))
            
            cnt = len(eventlst) 
            
            f1 = False
            
            for i in range(cnt):
                
                
                cnt1 = len(eventlst[i].custlist) 
                
                for j in range(cnt1): 
                    
                    if int(eventlst[i].custlist[j].refcode) == refcode:
                           
                        print("Event Name : %s \n Place : %s \n Event Date : %s \n Event Time : %s \n" % (eventlst[i].geteventname(), eventlst[i].geteventplace(), eventlst[i].geteventdt(), eventlst[i].geteventtim()))
                        f1 = True
            
            if f1 == False:
                print("Customer did not book any event !!!")
                print()
        
        
        elif choice == 7:
            
            evtid = input("Input Event ID : ")
            f1 = False
            
            cnt = len(eventlst)
            
            for i in range(cnt):
                if eventlst[i].eventid == evtid:
                    eventlst[i].showCustList()
                    f1 = True
                    break
            
            if f1 == False:
                print("Event ID does not exists !!! ")
        
        
        elif choice == 8:
            break 
    
    
            
main()   
            
                            
                    
            
           
                
               
            
            
            
                    
            
            
                
            
            
        

    
    

