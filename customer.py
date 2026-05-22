# -*- coding: utf-8 -*-
"""

"""

class Customer:
    
    
    def __init__(self, refcode, custname, emailaddrs, custtyp):
        self.refcode = refcode
        self.custname = custname
        self.emailaddrs = emailaddrs
        self.custtyp = custtyp
    
    
    def getrefcode(self):
        return self.refcode
    
    def setrefcode(self, refcode):
        self.refcode = refcode
    
    def getcustname(self):
        return self.custname
    
    def setcustname(self, custname):
        self.custname = custname
    
    def getemailaddrs(self):
        return self.emailaddrs
    
    def setemailaddrs(self, emailaddrs):
        self.emailaddrs = emailaddrs
    
    def getcusttyp(self):
        return self.custtyp
    
    def setcusttyp(self, custtyp):
        self.custtyp = custtyp
    
   
    def __repr__(self):
        msg = str(self.refcode) + ","
        msg += self.custname + ","
        msg += self.emailaddrs + ","
        msg += self.custtyp
        
        return msg
 