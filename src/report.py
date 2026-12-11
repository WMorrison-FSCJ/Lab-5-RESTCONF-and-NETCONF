import json
import xmltodict
from common import DATA, log

def as_list(x):
    return x if isinstance(x, list) else [x]

def load_json(n):
    try:
        with open(DATA / f"restconf_{n}.json") as f:
            d = json.load(f)
        log(f"PARSE_JSON_OK:{n}")
        return d
    except (OSError, ValueError) as e:
        log(f"PARSE_JSON_FAIL:{n} ({e})")
        return {}

def load_xml(n):
    try:
        with open(DATA / f"netconf_{n}.xml") as f:
            d = xmltodict.parse(f.read())
        log(f"PARSE_XML_OK:{n}")
        return d
    except Exception as e:
        log(f"PARSE_XML_FAIL:{n} ({e})")
        return {}

def dig(d, *keys):
    for k in keys:
        if not isinstance(d, dict) or k not in d:
            return "N/A"
        d = d[k]
    return d

# RESTCONF (JSON -> dict)
r_host = dig(load_json(1), "Cisco-IOS-XE-native:hostname")
r_ver = dig(load_json(2), "Cisco-IOS-XE-native:version")
r_ifs = dig(load_json(3), "ietf-interfaces:interfaces-state", "interface")
r_up = sum(1 for i in as_list(r_ifs) if isinstance(i, dict) and i.get("oper-status") == "up")

# NETCONF (XML -> dict)
native = dig(load_xml(1), "rpc-reply", "data", "native")
n_host, n_ver = dig(native, "hostname"), dig(native, "version")
n_ifs = dig(load_xml(2), "rpc-reply", "data", "interfaces-state", "interface")
n_up = sum(1 for i in as_list(n_ifs) if isinstance(i, dict) and i.get("oper-status") == "up")

report = f"""LAB 5 REPORT: RESTCONF vs NETCONF

Field          RESTCONF (JSON)   NETCONF (XML)
Hostname       {r_host:<17} {n_host}
Version        {r_ver:<17} {n_ver}
Interfaces up  {r_up:<17} {n_up}

Both protocols read the same YANG data; RESTCONF delivered JSON over HTTPS,
NETCONF delivered XML over SSH.
"""

(DATA / "reports" / "lab5_report.txt").write_text(report)
print(report)
log("REPORT_SAVED=lab5_report.txt")
