# -*- coding: utf-8 -*-
"""

"""
from datetime import datetime

from customer import Customer

class Event:
    
    custlist = []  
    bookedseat = 0
    availseat = 0
    
    
    def __init__(self, eventid, eventname, eventplace, eventdt, eventtim, noseat):
        self.custlist = []
        self.eventid = eventid
        self.eventname = eventname
        self.eventplace = eventplace
        self.eventdt = eventdt
        self.eventtim = eventtim
        self.noseat = noseat;
        self.availseat = self.noseat - self.bookedseat
    
    
    def geteventid(self):
        return self.eventid
    
    def seteventid(self, eventid):
        self.eventid = eventid
        
    def geteventname(self):
        return self.eventname
    
    def seteventname(self, eventname):
        self.eventname = eventname
    
    def geteventplace(self):
        return self.eventplace
    
    def seteventplace(self, eventplace):
        self.eventplace = eventplace
    
    def geteventdt(self):
        return self.eventdt
    
    def seteventdt(self, eventdt):
        self.eventdt = eventdt
    
    def geteventtim(self):
        return self.eventtim
    
    def seteventtim(self, eventtim):
        self.eventtim = eventtim
        
    def getnoseat(self):
        return self.noseat
    
    def setnoseat(self, noseat):
        self.noseat = noseat
    
    def getbookedseat(self):
        return self.bookedseat
    
    def getavailseat(self):
        return self.availseat
    
    
    def makereservation(self,cust):
        if self.custlist.count(cust) > 0: 
            print("%s have booked seat in event" % (cust.getcustname()))
        else:
            if self.bookedseat < self.noseat:   
                self.custlist.append(cust) 
                self.bookedseat = self.bookedseat + 1  
                self.availseat = self.noseat - self.bookedseat  
            else:
                print("Event is sold out !!!")
    
    
    def cancelreservation(self, cust):
        
        dtfmt = "%Y-%m-%d %H:%M:%S.%f"
        edate = datetime.strptime(self.eventdt,"%m/%d/%Y").date()  
        cdate = datetime.strptime(str(datetime.now()), dtfmt).date() 
        daycount =  edate - cdate  
        
        if int(daycount.days) > 1:  
            self.custlist.remove(cust) 
            self.bookedseat = self.bookedseat - 1  
            self.availseat = self.noseat - self.bookedseat 
        else:
            print("Cannot Cancel reservation with < 24 hrs left for event")
    
    def showCustList(self):
        for c in self.custlist:
            print(c)
    
    
    
    def __repr__(self):
        
        msg = self.eventid + ","
        msg += self.eventname + ","
        msg += self.eventplace + ","
        msg += self.eventdt + ","
        msg += self.eventtim + ","
        msg += str(self.noseat) + ","
        msg += str(self.bookedseat) + ","
        msg += str(self.availseat)
        return msg
    
    
            
        
        
        
            

