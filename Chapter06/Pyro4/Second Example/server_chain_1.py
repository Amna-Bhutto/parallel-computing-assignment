# =========================================================
# Course: Parallel and Distributed Computing
# File: server_chain_1.py (Chapter 06 - Pyro4, Second Example)
#
# Original: server "1" was a Chain object that passed the
#           message to server "2".
#
# Modified: Courier hubs example.
#   - This server is the KARACHI hub.
#   - It passes the parcel to the LAHORE hub.
#
# Main idea: each server registers its hub in the name server
# so the other hubs can find it by name.
# =========================================================
import Pyro4                   # library for remote Python objects
import chainTopology           # the Chain class (chainTopology.py)

current_hub = "Karachi"        # CHANGED: this hub's name
next_hub = "Lahore"            # CHANGED: the next hub in the ring

# The name under which this hub is registered in the name server
servername = chainTopology.HUB_PREFIX + current_hub

daemon = Pyro4.core.Daemon()                       # receives remote calls
obj = chainTopology.Chain(current_hub, next_hub)   # create this hub's object
uri = daemon.register(obj)                         # get the object's address
ns = Pyro4.locateNS()                              # find the running name server
ns.register(servername, uri)                       # register the hub by name

print("%s hub started" % current_hub)              # CHANGED: new message
daemon.requestLoop()                               # wait for calls