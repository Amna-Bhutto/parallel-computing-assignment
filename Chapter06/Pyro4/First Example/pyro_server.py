# =========================================================
# Course: Parallel and Distributed Computing
# File: pyro_server.py (Chapter 06 - Pyro4, First Example)
#
# Original: a Server object had one method, welcomeMessage(),
#           and was registered in the Pyro name server.
#
# Modified: Hotel reception example.
#   - The SERVER is the hotel front desk.
#   - A CLIENT (guest) calls its methods from another program:
#       welcomeMessage(name) -> welcomes the guest
#       calculateBill(nights) -> CHANGED: new method, gives the bill
#
# Main idea: Pyro4 lets one program call the methods of an
# object that lives in ANOTHER program (remote method call).
# The name server must be running BEFORE this file starts.
# =========================================================
import Pyro4                   # library for remote Python objects

ROOM_PRICE = 8000              # CHANGED: price of one night in Rs

class Reception(object):       # CHANGED: class renamed from Server
    @Pyro4.expose              # makes this method callable from outside
    def welcomeMessage(self, name):
        return "Welcome to Hotel Sunrise, " + str(name)    # CHANGED: new text

    @Pyro4.expose              # CHANGED: second remote method
    def calculateBill(self, nights):
        return "Your bill for " + str(nights) + " night(s) is Rs " + str(nights * ROOM_PRICE)

def startServer():
    desk = Reception()                   # create the object that guests will call
    daemon = Pyro4.Daemon()              # the Pyro daemon receives remote calls
    ns = Pyro4.locateNS()                # find the running name server
    uri = daemon.register(desk)          # register the object, get its address (URI)
    ns.register("hotel.reception", uri)  # CHANGED: new name guests will look up
    print("Reception is open. Object uri =", uri)
    daemon.requestLoop()                 # wait for calls from clients

if __name__ == "__main__":
    startServer()