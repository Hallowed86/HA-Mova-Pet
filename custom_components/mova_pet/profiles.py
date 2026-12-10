"""Private MOVA profile fields and local device associations."""


def pet_id(value):
    """Normalize positive MOVA IDs and ignore their unassigned sentinels."""
    if type(value) is int and value > 0:
        return str(value)
    if isinstance(value, str) and value.isascii() and value.isdecimal() and len(value) <= 24:
        number = int(value)
        return str(number) if number > 0 else None
    return None


PROFILE_FIELDS = (
    "birthDate", "petType", "sex", "sterilization", "varietyId", "varietyName",
    "isBindDevice", "isBindThisDevice", "isSharePet", "toiletStatus",
    "toiletLowerLimit", "toiletUpperLimit",
)


def _profile_value(value):
    if value is None or type(value) in (bool, int, float):
        return value
    if isinstance(value, str) and len(value) <= 120 and all(c.isalnum() or c in " ._'-" for c in value):
        return value
    return None


def parse_profiles(payload, avatar_references=None):
    """Read profiles. Collect temporary image references separately when requested."""
    candidates = [payload] if isinstance(payload, list) else (
        [value for value in payload.values() if isinstance(value, list)]
        if isinstance(payload, dict) else []
    )
    lists = [rows for rows in candidates
             if rows and all(isinstance(row, dict) and "id" in row and "nickName" in row for row in rows)]
    if not lists and len(candidates) == 1 and not candidates[0]:
        return []
    if len(lists) != 1:
        return None
    result = {}
    references = {}
    for row in lists[0]:
        identifier = pet_id(row["id"])
        name = row["nickName"]
        if not identifier or not isinstance(name, str) or not name.strip():
            return None
        weight = row.get("weight")
        reference = row.get("petAvatar")
        if "petAvatar" in row and (isinstance(reference, str) or reference is None):
            references[identifier] = reference or None
        result[identifier] = {
            "id": identifier,
            "name": name.strip()[:100],
            "weight_g": weight if type(weight) is int and 0 < weight <= 50000 else None,
            "mova_linked": row.get("isBindThisDevice") is True,
            "fields": {key: _profile_value(row[key]) for key in PROFILE_FIELDS if key in row},
            "has_avatar": bool(row.get("petAvatar")),
            "has_abnormal_picture": bool(row.get("toiletAbnormalPicture")),
            "has_abnormal_record": bool(row.get("toiletAbnormalRecord")),
        }
    if avatar_references is not None:
        avatar_references.update(references)
    return list(result.values())
