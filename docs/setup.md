# Setup

## Cabling
| From | To | Type |
| --- | --- | --- |
| R1 G0/0/0 | Internet provider | WAN |
| R1 G0/0 | DSW1 G1/0/22 | Routed, 10.10.10.0/30 |
| R1 G0/1 | DSW2 G1/0/22 | Routed, 10.10.11.0/30 |
| DSW1 G1/0/23-24 | DSW2 G1/0/23-24 | LACP trunk |
| ASW1 F0/21-22 | DSW1 G1/0/1-2 | LACP trunk |
| ASW1 F0/23-24 | DSW2 G1/0/1-2 | LACP trunk |
| ASW2 F0/21-22 | DSW1 G1/0/3-4 | LACP trunk |
| ASW2 F0/23-24 | DSW2 G1/0/3-4 | LACP trunk |
| Server host | DSW1 G1/0/10 | Access, VLAN 50 |
| PC1, PC2 | ASW1 F0/1, F0/2 | Access, VLAN 10 and 20 |
| PC3 | ASW2 F0/1 | Access, VLAN 30 |

## Addressing
| VLAN | Name | IPv4 | IPv6 | Gateway |
| --- | --- | --- | --- | --- |
| 10 | SALES | 192.168.10.0/24 | 2001:db8:acad:10::/64 | HSRP |
| 20 | HR | 192.168.20.0/24 | 2001:db8:acad:20::/64 | HSRP |
| 30 | IT | 192.168.30.0/24 | 2001:db8:acad:30::/64 | HSRP |
| 50 | SERVERS | 192.168.50.0/24 | 2001:db8:acad:50::/64 | HSRP |
| 99 | MANAGEMENT | 192.168.99.0/24 | 2001:db8:acad:99::/64 | HSRP |
| 999 | NATIVE-UNUSED | None | None | None |

The IPv4 virtual gateway is `.1`, DSW1 is `.2`, DSW2 is `.3`, ASW1 is `.11` and ASW2 is `.12` (VLAN 99).

## Order
1. Erase each lab device (`write erase`, delete `vlan.dat`, reload).
2. Configure DSW1, then DSW2, then the access switches, so VTP has a server.
3. Configure R1.
4. Configure the server VM, then connect the PCs.
5. Save with `write memory`.
