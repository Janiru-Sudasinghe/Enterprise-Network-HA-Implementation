# Netsec Redundant Enterprise Lab

> A physical Cisco lab with VLAN segmentation, HSRP gateway redundancy, OSPF and Windows Server services hosted on VMware Workstation.

![Status](https://img.shields.io/badge/Status-Completed-success) ![License](https://img.shields.io/badge/License-MIT-blue)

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
This personal project is an individual build of a small enterprise network on physical Cisco hardware. It addresses gateway availability and traffic segmentation, with server services running on a virtual machine. The project is complete.

## Objectives
- Separate Sales, HR and native traffic into VLANs 10, 20 and 99.
- Keep a default gateway available if one distribution switch fails.
- Route between the internal networks with single-area OSPF.
- Relay DHCP requests to a central Windows Server.

## Architecture
```mermaid
flowchart TB
  subgraph Core
    R1[R1 router]
  end
  subgraph Distribution
    DSW1[DSW1: HSRP active]
    DSW2[DSW2: HSRP standby]
  end
  subgraph VLAN10[VLAN 10 Sales]
    PC1[PC1]
  end
  subgraph VLAN20[VLAN 20 HR]
    PC2[PC2]
  end
  DSW1 ---|10.10.10.0/30| R1
  DSW2 ---|10.10.11.0/30| R1
  DSW1 ===|LACP EtherChannel| DSW2
  PC1 --- DSW1
  PC2 --- DSW2
```
The diagram shows the links defined in the distribution switch configurations. The lab also has access switches ASW1 and ASW2, a third host and a server; see the network diagram under [Screenshots and Demo](#screenshots-and-demo).

| Component | Role | Zone | Version |
| --- | --- | --- | --- |
| R1 | Cisco ISR router | Core | Cisco IOS |
| DSW1, DSW2 | Layer 3 switches | Distribution | Cisco IOS |
| ASW1, ASW2 | Layer 2 switches | Access | Cisco IOS |
| Server VM | DHCP and DNS | 192.168.50.10 (DHCP relay target) | Windows Server 2019 |

## Workflow
```mermaid
sequenceDiagram
  participant C as Client
  participant G as Active gateway
  participant S as DHCP server
  C->>G: DHCP broadcast
  G->>S: Relay to 192.168.50.10
  S-->>G: DHCP offer
  G-->>C: Address lease
```
1. A client requests an address in its VLAN.
2. The switch virtual interface relays the request using `ip helper-address`.
3. Clients use the HSRP virtual address (`.1`) as their IPv4 gateway. DSW1 has priority 150 and preempts; DSW2 has priority 100.
4. The distribution switches advertise the internal networks and uplinks with OSPF process 10, area 0.

## Tech Stack
| Tool | Version | Purpose |
| --- | --- | --- |
| Cisco IOS | Not recorded | Switching and routing |
| VMware Workstation Pro | Latest release at the time of the build | Server virtualisation |
| Windows Server | 2019 | DHCP and DNS |

## Repository Structure
```
Netsec-Redundant-Enterprise-Lab/
├── README.md        # Project documentation
├── LICENSE          # MIT licence
├── SECURITY.md      # How to report security issues
├── CHANGELOG.md     # Change history
├── .gitignore       # Files kept out of Git
├── assets/          # Diagrams and photos
├── configs/         # Cisco command files
├── detections/      # Not applicable (explained inside)
├── scripts/         # Not applicable (explained inside)
├── docs/            # Setup, workflow and troubleshooting
└── tests/           # Test record
```

## Prerequisites
- One Cisco ISR router, two Layer 3 switches, two Layer 2 switches and console access.
- Three host PCs and a machine running VMware Workstation Pro.
- A Windows Server 2019 virtual machine.
- Working knowledge of VLANs, routing and DHCP.

## Setup Guide
1. Cable the devices. Check: `show ip interface brief`.
2. Create the VLANs and trunks. Check: `show vlan brief` and `show interfaces trunk`.
3. Build the LACP EtherChannel. Check: `show etherchannel summary`.
4. Configure the SVIs and HSRP. Check: `show standby brief`.
5. Configure OSPF. Check: `show ip ospf neighbor`.
6. Set up DHCP and DNS on the server. Check: a client receives a lease.

More detail is in [docs/setup.md](docs/setup.md).

## Configuration
| File in configs/ | What it controls | Key settings |
| --- | --- | --- |
| [L3-Switch-DSW1.md](configs/cisco-ios/L3-Switch-DSW1.md) | Primary distribution switch | HSRP priority 150, STP priority 24576 |
| [L3-Switch-DSW2.md](configs/cisco-ios/L3-Switch-DSW2.md) | Backup distribution switch | HSRP priority 100, STP priority 28672 |
| [L2-Switch-ASW1.md](configs/cisco-ios/L2-Switch-ASW1.md) | Access switch 1 | Access layer |
| [L2-Switch-ASW2.md](configs/cisco-ios/L2-Switch-ASW2.md) | Access switch 2 | Access layer |
| [Core-Router-R1.md](configs/cisco-ios/Core-Router-R1.md) | Router command reference | Examples of IPv6, HSRP, ACL and NAT commands |

The R1 file is a command reference with alternative examples, not a running configuration of this topology. See [configs/README.md](configs/README.md).

## Usage
Connect a host to an access port in VLAN 10 or 20 and set it to obtain an address automatically. Use `show standby brief` to see which switch is the active gateway.

The lab also included VTP, port security, NAT/PAT, ACLs, SSH, Syslog and TFTP. The published distribution switch files do not contain these settings.

## Detections and MITRE ATT&CK Mapping
Not applicable: this is a network infrastructure lab and contains no detection rules.

## Testing and Results
| Test | Expected | Actual | Evidence link |
| --- | --- | --- | --- |
| IPv6 failover | Connectivity continues when the primary path fails | Passed, as reported by the author | [Test record](tests/README.md); no output was captured |

## Screenshots and Demo
![Network topology diagram of the lab](assets/diagrams/network_diagram.jpg)

*Network topology.*

![Front view of the rack with Cisco equipment](assets/screenshots/Rack-Setup-Front.jpg)

*Front of the rack.*

![Cabling at the rear of the rack](assets/screenshots/Cabling-Rear.jpg)

*Rear cabling.*

No command-line screenshots or recordings were captured.

## Troubleshooting
| Symptom | Likely cause | Check or fix |
| --- | --- | --- |
| EtherChannel stays down | Member port settings differ | Compare both ends with `show etherchannel summary` |
| Both switches show HSRP active | VLAN is not passing between them | Check `show interfaces trunk` |
| No DHCP lease | Server unreachable or no matching scope | Ping the server and check the scope |
| No OSPF neighbour | Subnet or area mismatch | Check `show ip ospf interface` |

These are general checks for this design, not a log of faults met during the build.

## Security and Ethics
This is a lab for equipment the author is authorised to use. Addresses are private or documentation ranges. Passwords in the R1 reference are replaced with `<REDACTED>` in current files; older Git history still holds the example values, so never reuse them.

## Lessons Learned
- Gateway redundancy depends on the Layer 2 path between both switches as well as HSRP.
- Verification output should be captured while the lab is built.
- Limitations: the published IPv6 settings show no HSRP for IPv6 or OSPFv3, software versions were not recorded, and no command output was kept.

## Roadmap
- [ ] Capture `show` command output for each stage.
- [ ] Add HSRP for IPv6 and OSPFv3, then retest failover.
- [ ] Replace the R1 command reference with its real running configuration.
- [ ] Record Cisco models and IOS versions.

## References
- The device command files in [configs/](configs/README.md).

## Author
Janiru Sudasinghe: [GitHub](https://github.com/Janiru-Sudasinghe)

## License
Released under the [MIT License](LICENSE).
