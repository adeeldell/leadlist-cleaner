from leadlist_cleaner.core import clean_rows, email_status, normalize_phone, apply_preset, domain_of, quality_score, domain_resolves

def test_dedupe_by_email():
    rows=[{"Name":"Ali","Email":"ALI@Example.com","Company":"ACME LTD."},{"Name":"Ali","Email":"ali@example.com","Company":"Acme Ltd"}]
    out, stats = clean_rows(rows)
    assert len(out)==1 and stats["duplicates_removed"]==1
    assert out[0]["email"]=="ali@example.com"

def test_email_status():
    assert email_status("a@company.com")=="ok"
    assert email_status("a@gmail.com")=="free_domain"
    assert email_status("not-an-email")=="invalid"
    assert email_status("")=="missing"

def test_phone():
    assert normalize_phone("+92 320 0610912")=="+923200610912"
    assert normalize_phone("(555) 010-1234")=="5550101234"

def test_preset_and_score():
    rows=[{"name":"Ali","email":"ali@acme.com","phone":"+1","company":"Acme","email_status":"ok"}]
    assert apply_preset(rows,"gohighlevel")[0]["Business Name"]=="Acme"
    assert domain_of("ali@acme.com")=="acme.com"
    assert quality_score(rows[0])==100

def test_domain_resolves_empty():
    assert domain_resolves("") is False
    assert domain_resolves(None) is False
