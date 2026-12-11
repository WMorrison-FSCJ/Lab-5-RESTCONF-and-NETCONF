from ncclient import manager
from common import DATA, log, get_credentials

HOST, USER, PASSWORD = get_credentials()

FILTERS = {
    1: """<native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
            <hostname/><version/>
          </native>""",
    2: """<interfaces-state xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces"/>""",
}

try:
    m = manager.connect(host=HOST, port=830, username=USER, password=PASSWORD,
                        hostkey_verify=False, timeout=10,
                        allow_agent=False, look_for_keys=False)
except Exception as e:
    log(f"NETCONF_CONNECT_FAIL ({e})")
    raise SystemExit(1)

with m:
    log("CONNECT_OK: NETCONF")
    for n, flt in FILTERS.items():
        try:
            reply = m.get(filter=("subtree", flt))
        except Exception as e:
            log(f"NETCONF_RPC_FAIL:{n} ({e})")
            continue
        log(f"NETCONF_RPC_OK:{n}")
        with open(DATA / f"netconf_{n}.xml", "w") as f:
            f.write(reply.xml)
        log(f"RAW_SAVED=netconf_{n}.xml")
