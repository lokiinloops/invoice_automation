# Invoice Processing & Data Extraction

## Project Description

Automated invoice data extraction and validation system. Extracts invoice information from text files, validates data quality, and generates professional reports.

## Problem It Solves

Accounting teams spend 15-20 minutes per invoice manually:
- Opening invoice files
- Copying invoice numbers
- Typing customer names
- Recording amounts
- Checking due dates

This script extracts all data in seconds and validates it automatically.

## How It Works

### Input
- `sample_invoices.txt` - Text file with invoice records

### Process
1. **Parse** - Extracts invoice records from text
2. **Validate** - Checks data quality
   - Invoice numbers (format: INV-YYYY-XXX)
   - Dates (YYYY-MM-DD format)
   - Amounts (valid dollar amounts)
   - Email addresses (valid format)
3. **Calculate** - Sums invoice totals by status
4. **Identify Risks** - Flags overdue and high-value invoices
5. **Report** - Generates professional summary

### Output
- `extracted_invoices.json` - Structured invoice data
- `invoice_summary.txt` - Professional report
- `validation_report.txt` - Data quality issues

## Features

✅ Automatic invoice data extraction  
✅ Email validation  
✅ Amount validation  
✅ Overdue invoice detection  
✅ High-value invoice flagging  
✅ Professional report generation  
✅ JSON export for integration  

## Technologies Used
- Python 3.x
- JSON processing
- Text parsing
- Data validation

## How to Use

1. Prepare your invoices in the same format as `sample_invoices.txt`
2. Run the script:
```bash
python invoice_processing.py
```

3. Check the generated files:
   - `invoice_summary.txt` - Read the report
   - `extracted_invoices.json` - Use data in other programs
   - `validation_report.txt` - Check for any data issues

## Example Output
```
INVOICE PROCESSING REPORT

DATA SUMMARY
Total Invoices: 5
Valid Invoices: 4
Validation Errors: 1

INVOICE STATUS
Paid: $18,500.00 (2 invoices)
Pending: $11,650.00 (2 invoices)
Overdue: $0.00 (0 invoices)

AVERAGE INVOICE: $7,287.50

EXTRACTED INVOICES
├─ INV-2024-001 | Acme Corporation | $5,500.00 | Paid
├─ INV-2024-002 | Tech Startup Inc | $2,750.00 | Pending
├─ INV-2024-003 | Global Solutions Ltd | $8,900.00 | Pending
└─ INV-2024-005 | Finance Partners | $12,000.00 | Paid

RISK ALERTS
⚠️ Validation Error: INV-2024-004 has invalid amount
```
## Business Impact

- Reduces manual invoice processing from 15-20 minutes per invoice to 5 seconds
- Eliminates data entry errors
- Automatically flags overdue and high-value invoices
- Exports clean data ready for accounting software

## Next Steps
- Add PDF invoice processing (OCR)
- Add email notification for overdue invoices
- Integrate with accounting software API
- Add automatic payment reminders

## Author
Muhammad Bilal Anwar

## Date Created
March 2026
```
