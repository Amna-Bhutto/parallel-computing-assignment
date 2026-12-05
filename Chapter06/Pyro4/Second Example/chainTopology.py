# =========================================================
# Course: Parallel and Distributed Computing
# File: chainTopology.py (Chapter 06 - Pyro4, Second Example)
#
# Original: a Chain object received a message, added its own
#           name to it and passed it to the next object. The
#           objects were called "1", "2" and "3".
#
# Modified: Courier hubs example.
#   - Every Chain object is a COURIER HUB (Karachi, Lahore,
#     Islamabad).
#   - A parcel (the message) travels from hub to hub and
#     each hub writes its name on it.
#   - When the parcel returns to a hub it has already visited,
#     the chain is closed.
#
# Main idea: remote objects can call other remote objects.
# The servers form a ring, and the answer travels back
# through the same path.
# =========================================================
import Pyro4                   # library for remote Python objects

# CHANGED: the common start of every hub's registered name
HUB_PREFIX = "courier.hub."

@Pyro4.expose                  # makes the methods callable from outside
class Chain(object):
    def __init__(self, name, next_hub):
        self.name = name                   # this hub's own name
        self.next_hub_name = next_hub      # CHANGED: name of the next hub
        self.next_hub = None               # remote connection, created on first use

    def process(self, message):
        # Connect to the next hub the first time it is needed
        if self.next_hub is None:
            self.next_hub = Pyro4.core.Proxy("PYRONAME:" + HUB_PREFIX + self.next_hub_name)

        if self.name in message:
            # The parcel is back at a hub it already visited
            print("Parcel is back at %s hub; the delivery ring is closed!" % self.name)    # CHANGED: new text
            return ["completed at " + self.name]
        else:
            print("%s hub is sending the parcel to %s hub" % (self.name, self.next_hub_name))    # CHANGED: new text
            message.append(self.name)                      # write this hub's name on the parcel
            result = self.next_hub.process(message)        # remote call to the next hub
            result.insert(0, "passed on from " + self.name)    # add this hub to the answer
            return result