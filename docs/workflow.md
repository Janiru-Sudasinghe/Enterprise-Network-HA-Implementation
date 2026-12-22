# Workflow
1. A client in VLAN 10 or 20 requests an address, and the gateway relays the request to the server.
2. The client sends traffic to the HSRP virtual gateway.
3. The active distribution switch routes it, using OSPF for other internal networks.
4. If DSW1 fails, DSW2 takes over the IPv4 virtual gateway. DSW1 reclaims the role on recovery because preempt is enabled.
