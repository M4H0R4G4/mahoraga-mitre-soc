from techniques import MITRE_TECHNIQUES

DETECTION_CAPABILITIES = {
    "T1566": True,
    "T1059": True,
    "T1547": False,
    "T1003": True,
    "T1021": False,
    "T1041": True
}

def detect_technique(tech_id):
    return DETECTION_CAPABILITIES.get(tech_id, False)
