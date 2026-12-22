"""Static cross-checks of the device configurations. Run from the repository root."""
import ipaddress, re, sys
from pathlib import Path

cfg = {p.stem: p.read_text() for p in Path("configs/cisco-ios").glob("*.cfg")}
errors = []

def check(ok, message):
    if not ok:
        errors.append(message)

def blocks(text):
    """Map each interface header to its indented lines."""
    out, key = {}, None
    for line in text.splitlines():
        if line.startswith("interface "):
            key = line[10:]
            out[key] = []
        elif key and line.startswith(" "):
            out[key].append(line.strip())
        else:
            key = None
    return out

addresses = [a for t in cfg.values() for a in re.findall(r"^ ip address (\d\S+)", t, re.M)]
check(len(addresses) == len(set(addresses)), "duplicate IPv4 address")

for a, port_a, b, port_b in [("R1", "GigabitEthernet0/0", "DSW1", "GigabitEthernet1/0/22"),
                             ("R1", "GigabitEthernet0/1", "DSW2", "GigabitEthernet1/0/22")]:
    nets = []
    for dev, port in [(a, port_a), (b, port_b)]:
        line = next(l for l in blocks(cfg[dev])[port] if l.startswith("ip address"))
        nets.append(ipaddress.ip_interface("/".join(line.split()[2:])).network)
    check(nets[0] == nets[1], f"{a}-{b} link subnet differs")

def trunk(dev, peer):
    for lines in blocks(cfg[dev]).values():
        if f"description LACP to {peer}" in lines:
            return sorted(l for l in lines if l.startswith(("switchport trunk", "channel-group 1 mode", "switchport mode")) and "channel-group" not in l)
    return None

for a, b in [("DSW1", "DSW2"), ("DSW1", "ASW1"), ("DSW1", "ASW2"), ("DSW2", "ASW1"), ("DSW2", "ASW2")]:
    check(trunk(a, b) is not None and trunk(a, b) == trunk(b, a), f"{a}-{b} trunk differs")

vlans = set(re.findall(r"^vlan (\d+)$", cfg["DSW1"], re.M))
for dev, text in cfg.items():
    for v in re.findall(r"switchport access vlan (\d+)", text):
        check(v in vlans, f"{dev} uses undefined VLAN {v}")

for v in ["10", "20", "30", "50", "99"]:
    vips = [re.search(rf"standby {v} ip (\S+)", cfg[d]).group(1) for d in ("DSW1", "DSW2")]
    check(vips[0] == vips[1] == f"192.168.{v}.1", f"HSRP gateway differs on VLAN {v}")

for dev in ("ASW1", "ASW2"):
    check("ip default-gateway 192.168.99.1" in cfg[dev], f"{dev} gateway wrong")

for dev, text in cfg.items():
    for secret in re.findall(r"^\s*(?:enable secret|password|vtp password|username .* secret) (\S+)", text, re.M):
        check(secret == "<REDACTED>", f"{dev} contains a secret")

print("\n".join("FAIL: " + e for e in errors) or f"PASS: {len(cfg)} device files are consistent")
sys.exit(1 if errors else 0)
