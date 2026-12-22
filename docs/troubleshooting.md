# Troubleshooting
Common faults for this design and how to resolve them.

| Symptom | Likely cause | Check and fix |
| --- | --- | --- |
| EtherChannel suspended | Member or peer settings differ | `show etherchannel summary`; match mode, native VLAN and allowed VLANs |
| Access switch has no VLANs | VTP domain or password mismatch, or trunk down | `show vtp status`, `show interfaces trunk` |
| Both switches HSRP active | VLAN not passing between them | Check the DSW1 to DSW2 trunk with `show standby brief` |
| No DHCP lease | Option 82 inserted, uplink untrusted or scope missing | `show ip dhcp snooping`; confirm relay and scope |
| Static-address host loses traffic on a user VLAN | DAI has no binding for it | Use DHCP, or add an ARP ACL |
| Access port drops frames | Port security violation | `show port-security interface`; clear the sticky address |
| No OSPF neighbour | Passive interface, subnet or area mismatch | `show ip ospf interface brief` |
| No internet | Missing default route or NAT | `show ip route`, `show ip nat translations` |
| SSH refused | Client is not in VLAN 30 or no RSA key | `show ip ssh`, `show access-lists` |
