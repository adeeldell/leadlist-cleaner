import argparse, json, sys
from .core import clean_csv, CRM_PRESETS

def main(argv=None):
    p = argparse.ArgumentParser(prog="leadlist-cleaner", description="Deduplicate and validate a B2B lead list CSV for CRM import.")
    p.add_argument("input", help="Input CSV file")
    p.add_argument("-o", "--output", default="cleaned-leads.csv", help="Output CSV file")
    p.add_argument("--preset", choices=sorted(CRM_PRESETS), help="Rename columns for a CRM import preset")
    p.add_argument("--check-mx", action="store_true", help="Add a domain_resolves column using a DNS lookup")
    a = p.parse_args(argv)
    stats = clean_csv(a.input, a.output, preset=a.preset, check_mx=a.check_mx)
    print(json.dumps(stats, indent=2))
    return 0

if __name__ == "__main__":
    sys.exit(main())
