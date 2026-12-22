# Configurations
These are reference configurations written to match the design. They are **not** `show running-config` captures and have not yet been verified on hardware.

| File | Device |
| --- | --- |
| [cisco-ios/R1.cfg](cisco-ios/R1.cfg) | Edge router |
| [cisco-ios/DSW1.cfg](cisco-ios/DSW1.cfg) | Primary distribution switch |
| [cisco-ios/DSW2.cfg](cisco-ios/DSW2.cfg) | Backup distribution switch |
| [cisco-ios/ASW1.cfg](cisco-ios/ASW1.cfg) | Access switch for Sales and HR |
| [cisco-ios/ASW2.cfg](cisco-ios/ASW2.cfg) | Access switch for IT |
| [windows-server/dhcp-dns.md](windows-server/dhcp-dns.md) | DHCP and DNS server |

Replace every `<REDACTED>` with your own strong value. Use the same VTP password on all four switches.
