# Redundant Enterprise Network Lab

> A Cisco lab design with VLAN segmentation, HSRP gateway failover, OSPF, LACP and central Windows Server DHCP and DNS.

![Hardware verification](https://img.shields.io/badge/Hardware_verification-Pending-yellow) ![License](https://img.shields.io/badge/License-MIT-blue)

![Animated project flow](assets/diagrams/flow.svg)

## Table of Contents
- [Overview](#overview)
- [Objectives](#objectives)
- [Architecture](#architecture)
- [Workflow](#workflow)
- [Tech Stack](#tech-stack)
- [Repository Structure](#repository-structure)
- [Prerequisites](#prerequisites)
- [Setup Guide](#setup-guide)
- [Configuration](#configuration)
- [Usage](#usage)
- [Detections and MITRE ATT&CK Mapping](#detections-and-mitre-attck-mapping)
- [Testing and Results](#testing-and-results)
- [Screenshots and Demo](#screenshots-and-demo)
- [Troubleshooting](#troubleshooting)
- [Security and Ethics](#security-and-ethics)
- [Lessons Learned](#lessons-learned)
- [Roadmap](#roadmap)
- [References](#references)
- [Author](#author)
- [License](#license)

## Overview
This project is a small enterprise network built on physical Cisco hardware, addressing gateway availability, departmental segmentation and central network services. It was designed and built individually.

- **First published:** December 2025
- **Revised:** December 2026
- **State:** physical lab assembled; the revised reference configurations are awaiting hardware verification

## Objectives
- Separate Sales, HR, IT, server and management traffic into VLANs.
- Keep a default gateway available if a distribution switch or its uplink fails.
- Give every access switch redundant links to both distribution switches.
- Serve DHCP and DNS from one Windows Server.
- Restrict device management to the IT VLAN and keep Sales and HR apart.

## Architecture
![Animated 3D architecture diagram](assets/diagrams/architecture.svg)

| Component | Role | Zone | Version |
| --- | --- | --- | --- |
| R1: Cisco 1941 | OSPF, NAT, internet edge | Edge | IOS 15.9(3)M |
| DSW1: Catalyst 3650 | HSRP active, STP root | Distribution | IOS XE 16.12 |
| DSW2: Catalyst 3650 | HSRP standby, secondary root | Distribution | IOS XE 16.12 |
| ASW1, ASW2: Catalyst 2960-Plus | User access | Access | IOS 15.2(7)E |
| Server VM | DHCP and DNS | Servers (VLAN 50) | Windows Server 2019 |
| PC1, PC2, PC3 | Sales, HR and IT clients | Endpoints | Not applicable: test clients |

Versions are the releases the configurations are written for. Each access switch uses one LACP channel to each distribution switch; Spanning Tree blocks the redundant path until it is needed.

## Workflow
![Animated 3D workflow diagram](assets/diagrams/workflow.svg)

1. **Client:** a PC connects to its access port.
2. **Access switch:** port security, DHCP snooping and ARP inspection apply.
3. **HSRP gateway:** the active switch relays the DHCP request.
4. **DHCP server:** 192.168.50.10 returns a lease.
5. **ACL check:** departmental rules filter the client's traffic.
6. **OSPF to R1:** permitted external traffic is routed to the edge.
7. **NAT to internet:** R1 translates the source address.

## Tech Stack
| Tool | Version | Purpose |
| --- | --- | --- |
| Cisco IOS | 15.9(3)M and 15.2(7)E | Router and access switches |
| Cisco IOS XE | 16.12 | Distribution switches |
| VMware Workstation Pro | Latest release at the time of the build | Server virtualisation |
| Windows Server | 2019 | DHCP and DNS |

Protocols: VLAN, 802.1Q, VTP, LACP, Rapid PVST+, HSRPv2, OSPFv2, OSPFv3, NAT overload, SSHv2, Syslog.

## Repository Structure
```
netsec-redundant-enterprise-lab/
├── README.md        # Project documentation
├── LICENSE          # MIT licence
├── SECURITY.md      # Security reporting
├── CHANGELOG.md     # Change history
├── .gitignore       # Files kept out of Git
├── assets/          # Diagrams and lab photos
├── configs/         # Cisco IOS and server settings
├── detections/      # Not applicable
├── scripts/         # Not applicable
├── docs/            # Setup, workflow, troubleshooting
└── tests/           # Consistency check and test plan
```

## Prerequisites
- Cisco 1941 router with a third Ethernet port (EHWIC-1GE-SFP-CU).
- Two Catalyst 3650 switches with a licence that supports OSPF, OSPFv3 and HSRP.
- Two Catalyst 2960-Plus switches, three PCs and console access.
- A host running VMware Workstation Pro with a Windows Server 2019 VM.
- Working knowledge of VLANs, routing and DHCP.

## Setup Guide
1. Cable the devices as listed in [docs/setup.md](docs/setup.md). Check: `show ip interface brief`.
2. Configure DSW1 and DSW2. Check: `show etherchannel summary`.
3. Configure ASW1 and ASW2. Check: `show vtp status` and `show interfaces trunk`.
4. Confirm the gateways. Check: `show standby brief`.
5. Configure R1. Check: `show ip ospf neighbor` and `show ip route`.
6. Set up [DHCP and DNS](configs/windows-server/dhcp-dns.md). Check: `ipconfig /all` on a PC.

## Configuration
| File in configs/ | What it controls | Key settings |
| --- | --- | --- |
| [R1.cfg](configs/cisco-ios/R1.cfg) | Edge router | OSPF, NAT overload |
| [DSW1.cfg](configs/cisco-ios/DSW1.cfg) | Primary distribution | HSRP 150, STP 24576, ACLs |
| [DSW2.cfg](configs/cisco-ios/DSW2.cfg) | Backup distribution | HSRP 100, STP 28672, ACLs |
| [ASW1.cfg](configs/cisco-ios/ASW1.cfg) | Sales and HR access | Port security, DHCP snooping, DAI |
| [ASW2.cfg](configs/cisco-ios/ASW2.cfg) | IT access | Port security, DHCP snooping, DAI |
| [dhcp-dns.md](configs/windows-server/dhcp-dns.md) | Server VM | Three DHCP scopes, DNS |

## Usage
- Connect a PC and set it to obtain an address automatically.
- Manage devices over SSH from the IT VLAN only.
- Check the active gateway with `show standby brief`.
- Back up a device with `copy running-config tftp:` to 192.168.50.10 (needs a TFTP service on the server).

## Detections and MITRE ATT&CK Mapping
Not applicable: this is a network infrastructure lab and contains no detection rules.

## Testing and Results
| Test | Expected | Actual | Evidence link |
| --- | --- | --- | --- |
| Static configuration consistency | Addresses, trunks, VLANs and gateways agree | Passed | [Check script](tests/check_consistency.py) |

Hardware tests of the revised configurations have not been run yet. The planned cases are in [tests/README.md](tests/README.md).

## Screenshots and Demo
![Stack of two Catalyst switches and two other units beside a configuration workstation](assets/screenshots/rack-setup-front.jpg)

*Lab equipment and configuration workstation.*

![Cisco router and switches joined with blue Ethernet cables](assets/screenshots/cabling-rear.jpg)

*Router and switch cabling.*

## Troubleshooting
Common faults for this design:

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

## Security and Ethics
This is a lab for equipment the author is authorised to use. Addresses are private or documentation ranges, `lab.example.com` is a reserved example domain, and all passwords are replaced with `<REDACTED>`. Earlier Git history holds default lab passwords, which must not be reused anywhere.

## Lessons Learned
Design takeaways:
- A standard EtherChannel cannot span two independent switches, so each access switch needs one channel per distribution switch.
- Gateway redundancy should track the uplink, not only the switch.
- DHCP snooping, option 82 and relay settings have to be planned together.

Limitations: one router, one server link to DSW1 and one internet connection are single points of failure. IPv6 is internal only. The configurations are not yet hardware verified.

## Roadmap
- [ ] Verify the configurations on the hardware and record the results.
- [ ] Capture command-line evidence.
- [ ] Give the server a redundant connection.
- [ ] Add NTP and SNMPv3 monitoring.

## References
- [Cisco recommended releases for Catalyst 2960, 3650 and related switches](https://www.cisco.com/c/en/us/support/docs/switches/catalyst-6500-series-switches/214946-recommended-releases-for-catalyst-2960-3.html)
- [Cisco IOS 15.9M support page](https://www.cisco.com/c/en/us/support/ios-nx-os-software/ios-15-9m-t/series.html)

## Author
Janiru Sudasinghe: [GitHub](https://github.com/Janiru-Sudasinghe)

## License
Released under the [MIT License](LICENSE).
