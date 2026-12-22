# Windows Server 2019 VM
Runs on VMware Workstation with a bridged network adapter cabled to DSW1 GigabitEthernet1/0/10.

| Setting | Value |
| --- | --- |
| IPv4 address | 192.168.50.10/24 |
| Default gateway | 192.168.50.1 (HSRP virtual IP) |
| DNS | Itself, with a forwarder for internet names |

| DHCP scope | Pool | Router (003) | DNS (006) |
| --- | --- | --- | --- |
| Sales | 192.168.10.21 to 192.168.10.254 | 192.168.10.1 | 192.168.50.10 |
| HR | 192.168.20.21 to 192.168.20.254 | 192.168.20.1 | 192.168.50.10 |
| IT | 192.168.30.21 to 192.168.30.254 | 192.168.30.1 | 192.168.50.10 |

IPv6 clients use SLAAC. Syslog and TFTP need a third-party service on this VM.
