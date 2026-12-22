import csv, re, socket
from collections import OrderedDict

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]{2,}$")
FREE_DOMAINS = {"gmail.com","yahoo.com","hotmail.com","outlook.com","icloud.com","aol.com"}

def clean_text(v):
    return re.sub(r"\s+", " ", (v or "").strip())

def normalize_email(v):
    return clean_text(v).lower()

def email_status(email):
    if not email: return "missing"
    if not EMAIL_RE.match(email): return "invalid"
    if email.split("@")[-1] in FREE_DOMAINS: return "free_domain"
    return "ok"

def normalize_phone(v):
    v = clean_text(v)
    if not v: return ""
    plus = v.startswith("+")
    digits = re.sub(r"\D", "", v)
    return ("+" + digits) if plus else digits

def normalize_company(v):
    v = clean_text(v)
    v = re.sub(r"[.,]+$", "", v)
    return v.title() if v.isupper() or v.islower() else v

def clean_rows(rows):
    seen = {}
    out, duplicates = [], 0
    for raw in rows:
        row = {clean_text(k).lower().replace(" ", "_"): clean_text(v) for k, v in raw.items() if k}
        row["email"] = normalize_email(row.get("email", ""))
        row["email_status"] = email_status(row["email"])
        row["domain"] = row["email"].split("@")[-1] if "@" in row["email"] else ""
        row["phone"] = normalize_phone(row.get("phone", ""))
        if row.get("company"): row["company"] = normalize_company(row["company"])
        key = row["email"] or (row.get("company","").lower(), row.get("name","").lower(), row["phone"])
        if key in seen:
            duplicates += 1
            continue
        seen[key] = row
        out.append(row)
    return out, {"input": len(rows), "output": len(out), "duplicates_removed": duplicates, "invalid_emails": sum(r["email_status"]=="invalid" for r in out), "free_domain_emails": sum(r["email_status"]=="free_domain" for r in out)}

def clean_csv(in_path, out_path, preset=None, check_mx=False):
    with open(in_path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    cleaned, stats = clean_rows(rows)
    for r in cleaned:
        r["quality_score"] = quality_score(r)
        if check_mx:
            r["domain_resolves"] = domain_resolves(r.get("domain", ""))
    if preset: cleaned = apply_preset(cleaned, preset)
    fields = list(OrderedDict.fromkeys(k for r in cleaned for k in r))
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(cleaned)
    return stats

CRM_PRESETS = {
    "gohighlevel": {"name": "Contact Name", "email": "Email", "phone": "Phone", "company": "Business Name", "city": "City"},
    "hubspot": {"name": "First Name", "email": "Email", "phone": "Phone Number", "company": "Company Name", "city": "City"},
    "pipedrive": {"name": "Person - Name", "email": "Person - Email", "phone": "Person - Phone", "company": "Organization - Name", "city": "Person - City"},
}

def domain_of(email):
    return email.split("@")[-1] if "@" in (email or "") else ""

def domain_resolves(domain):
    if not domain:
        return False
    try:
        socket.gethostbyname(domain)
    except (OSError, UnicodeError):
        return False
    return True

def apply_preset(rows, preset):
    mapping = CRM_PRESETS.get(preset, {})
    return [{mapping.get(k, k): v for k, v in r.items()} for r in rows]

def quality_score(row):
    score = 0
    if row.get("email_status") == "ok": score += 40
    elif row.get("email_status") == "free_domain": score += 20
    if row.get("phone"): score += 25
    if row.get("company"): score += 15
    if row.get("name"): score += 20
    return score
