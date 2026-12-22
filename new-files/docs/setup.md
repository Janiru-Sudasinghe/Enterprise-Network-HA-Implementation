# Setup
| Item | Value |
| --- | --- |
| VLAN 10 (DEPT-SALES) | 192.168.10.0/24, virtual gateway .1, DSW1 .2, DSW2 .3 |
| VLAN 20 (DEPT-HR) | 192.168.20.0/24, virtual gateway .1, DSW1 .2, DSW2 .3 |
| VLAN 99 (MGT-NATIVE) | Native VLAN on the trunk |
| DSW1 uplink | 10.10.10.2/30 |
| DSW2 uplink | 10.10.11.2/30 |
| DHCP relay target | 192.168.50.10 |

Apply the commands in [configs/cisco-ios](../configs/README.md) one section at a time and verify each before continuing. Interface names depend on the hardware model, so confirm them with `show ip interface brief`.
