# =========================================================
# Course: Parallel and Distributed Computing
# File: client_chain.py (Chapter 06 - Pyro4, Second Example)
#
# Original: the client sent the message ["hello"] to server "1"
#           and printed the result of the whole chain.
#
# Modified: Courier hubs example.
#   - The CLIENT is a customer who posts a parcel at the
#     KARACHI hub.
#   - The parcel travels Karachi -> Lahore -> Islamabad ->
#     Karachi, and the client prints the whole journey.
#
# Main idea: the client calls only the first hub. The hubs
# call each other, and the result comes back to the client.
# =========================================================
import Pyro4                   # library for remote Python objects
import chainTopology           # CHANGED: used for the shared hub name prefix

# Find the Karachi hub in the name server (CHANGED: new name)
karachi = Pyro4.core.Proxy("PYRONAME:" + chainTopology.HUB_PREFIX + "Karachi")

# CHANGED: the parcel starts as a list with one note
journey = karachi.process(["Parcel posted by customer"])

print("Parcel journey:")                       # CHANGED: nicer output
for step in journey:                           # print one line per step
    print("  -", step)