#!/bin/bash

# Check if URL argument is provided
if [ $# -ne 1 ]; then
  echo "Usage: $0 <csv_url>"
  exit 1
fi

CSV_URL="$1"

# Fetch CSV, skip header, extract required fields, sort by founding year
curl -s "$CSV_URL" | \
awk -F',' 'NR > 1 && $8 != "" {
    print $2 ", " $5 ", " $8
}' | \
sort -t',' -k3,3n
