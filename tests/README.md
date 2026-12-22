# Tests

## Static consistency check
`python tests/check_consistency.py` reads the configuration files and checks that addresses, VLANs, trunks and gateways agree. It does not emulate Cisco IOS.

## Hardware tests
Not yet run against these configurations. Save real output under the file names below in `assets/screenshots/`.

| Test | Commands | Capture as |
| --- | --- | --- |
| EtherChannel | `show etherchannel summary` | etherchannel.png |
| Trunks and VLANs | `show interfaces trunk`, `show vlan brief` | vlans.png |
| HSRP | `show standby brief` on both distribution switches | hsrp.png |
| OSPF | `show ip ospf neighbor`, `show ipv6 ospf neighbor` | ospf.png |
| DHCP | `ipconfig /all` on a PC | dhcp.png |
| NAT | `show ip nat translations` | nat.png |
| ACL | Ping PC2 from PC1, then `show access-lists` | acl.png |
| Failover | Continuous ping, then shut DSW1 G1/0/22 | failover.png |
