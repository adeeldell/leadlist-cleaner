# LeadList Cleaner

A small, dependency-free Python tool that prepares B2B contact lists for CRM import. It removes duplicate contacts, normalises emails, phone numbers and company names, and flags invalid or free-domain emails so bad records do not pollute your CRM.

Built from real lead-generation work: verified contact lists for gyms, salons, dentists, restaurants and other local businesses, imported into GoHighLevel, HubSpot, Pipedrive, Zoho and Salesforce.

## Install

```bash
pip install .
```

## Usage

```bash
leadlist-cleaner examples/leads.csv -o cleaned-leads.csv --preset gohighlevel
```

Output:

```json
{
  "input": 4,
  "output": 3,
  "duplicates_removed": 1,
  "invalid_emails": 1,
  "free_domain_emails": 1
}
```

## What it does

- Deduplicates by email, falling back to company + name + phone.
- Lowercases and trims emails, adds an `email_status` column: `ok`, `free_domain`, `invalid`, or `missing`.
- Normalises phone numbers to digits with a leading `+` when present.
- Tidies company names and whitespace in every field.
- Adds `domain` and a 0-100 `quality_score` to every contact.
- CRM export presets for GoHighLevel, HubSpot and Pipedrive column names.
- Works with any CSV that has an `Email` column; other columns pass through.
- Optional `--check-mx` DNS check adds a `domain_resolves` column.

## Roadmap

- Urdu/English name normalisation.

## Contributing

Issues and pull requests are welcome. Please add a test for any behaviour change and run:

```bash
PYTHONPATH=src python -m pytest tests -q
```

## License

MIT. See [LICENSE](LICENSE).
