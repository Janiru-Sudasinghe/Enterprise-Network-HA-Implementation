# Workflow
1. A PC connects to its access port and port security learns its MAC address.
2. The access switch accepts DHCP replies only from trusted uplinks.
3. The active distribution switch relays the DHCP request to 192.168.50.10.
4. The server leases an address with the HSRP virtual IP as gateway.
5. Departmental ACLs filter traffic as it enters the gateway.
6. OSPF carries permitted external traffic to R1.
7. R1 translates it with NAT overload and sends it to the internet.

## Failover
- **DSW1 fails:** DSW2 takes over the HSRP virtual gateways. The server VM is cabled only to DSW1, so DHCP and DNS are unavailable until DSW1 returns.
- **DSW1 uplink to R1 fails:** tracking lowers DSW1 priority from 150 to 90, and DSW2 (100) takes over.
- **One cable in an EtherChannel fails:** the remaining member carries the traffic.
