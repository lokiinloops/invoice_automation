import re
import json
import datetime

def process_invoices(input_file="sample_invoices.txt"):
    """
    Reads an invoice text file, validates the data,
    calculates metrics, and generates a formatted report.
    """
    
    # 1. Read the input file
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        print(f"Error: Could not find {input_file}")
        return

    # Normalize line endings
    content = content.replace('\r\n', '\n')
    
    # 3. Parse the text file
    raw_invoices = []
    blocks = content.strip().split('\n\n')
    
    for block in blocks:
        if not block.strip():
            continue
            
        lines = block.strip().split('\n')
        invoice_data = {}
        
        for line in lines:
            line = line.strip()
            if not line or line.startswith('INVOICE '):
                continue
                
            if line.startswith('Invoice #'):
                invoice_data['invoice_number'] = line.replace('Invoice #', '').strip()
            elif ':' in line:
                key, val = line.split(':', 1)
                key = key.strip()
                val = val.strip()
                
                if key == 'Date': 
                    invoice_data['date'] = val
                elif key == 'Customer': 
                    invoice_data['customer'] = val
                elif key == 'Amount': 
                    invoice_data['amount_str'] = val
                elif key == 'Due Date': 
                    invoice_data['due_date'] = val
                elif key == 'Description': 
                    invoice_data['description'] = val
                elif key == 'Contact': 
                    invoice_data['contact'] = val
                elif key == 'Payment Status': 
                    invoice_data['status'] = val
                    
        if invoice_data:
            raw_invoices.append(invoice_data)

    # 4. Validate each invoice
    valid_invoices = []
    validation_errors = []
    
    for inv in raw_invoices:
        errors = []
        inv_num = inv.get('invoice_number', '')
        
        # Validate Invoice Number (INV-YYYY-XXX)
        if not re.match(r'^INV-\d{4}-\d{3}$', inv_num):
            errors.append(f"Invalid or missing invoice number format: '{inv_num}'")
            
        # Validate Date (YYYY-MM-DD)
        date_str = inv.get('date', '')
        if not re.match(r'^\d{4}-\d{2}-\d{2}$', date_str):
            errors.append(f"Invalid or missing date format: '{date_str}'")
            
        # Validate Amount
        amt_str = inv.get('amount_str', '')
        amount_val = 0.0
        try:
            # Remove $ and commas, then convert to float
            clean_amt = amt_str.replace('$', '').replace(',', '')
            amount_val = float(clean_amt)
            inv['amount'] = amount_val
        except ValueError:
            errors.append(f"Invalid amount format: '{amt_str}'")
            
        # Validate Due Date (YYYY-MM-DD)
        due_date_str = inv.get('due_date', '')
        if not re.match(r'^\d{4}-\d{2}-\d{2}$', due_date_str):
            errors.append(f"Invalid or missing due date format: '{due_date_str}'")
            
        # Validate Contact Email (must contain @)
        contact = inv.get('contact', '')
        if '@' not in contact:
            errors.append(f"Invalid contact email format: '{contact}'")
            
        # Ensure status is one of the expected values
        status = inv.get('status', '')
        if status not in ['Paid', 'Pending', 'Overdue']:
            errors.append(f"Invalid or missing payment status: '{status}'")

        if errors:
            validation_errors.append({
                'invoice_number': inv_num if inv_num else 'UNKNOWN',
                'errors': errors
            })
        else:
            valid_invoices.append({
                'invoice_number': inv_num,
                'date': date_str,
                'customer': inv.get('customer', ''),
                'amount': amount_val,
                'due_date': due_date_str,
                'description': inv.get('description', ''),
                'contact': contact,
                'status': status
            })

    # 5. Calculate Metrics
    total_processed = len(raw_invoices)
    total_valid = len(valid_invoices)
    
    paid_count = 0
    pending_count = 0
    overdue_count = 0
    
    paid_amount = 0.0
    pending_amount = 0.0
    overdue_amount = 0.0
    
    # 6. Identify risks
    high_value_invoices = []
    overdue_invoices_list = []
    
    for inv in valid_invoices:
        status = inv['status']
        amt = inv['amount']
        
        if status == 'Paid':
            paid_count += 1
            paid_amount += amt
        elif status == 'Pending':
            pending_count += 1
            pending_amount += amt
        elif status == 'Overdue':
            overdue_count += 1
            overdue_amount += amt
            overdue_invoices_list.append(inv)
            
        if amt > 5000:
            high_value_invoices.append(inv)
            
    total_amount = paid_amount + pending_amount + overdue_amount
    average_amount = total_amount / total_valid if total_valid > 0 else 0.0

    # 8. Save extracted JSON data
    json_output = {
        "total_invoices": total_processed,
        "valid_invoices": total_valid,
        "invoices": valid_invoices,
        "summary": {
            "total_amount": total_amount,
            "paid_amount": paid_amount,
            "pending_amount": pending_amount,
            "overdue_amount": overdue_amount,
            "average_amount": average_amount
        }
    }
    
    with open('extracted_invoices.json', 'w', encoding='utf-8') as f:
        json.dump(json_output, f, indent=2)

    # 7. Generate professional summary report
    report_lines = []
    report_lines.append("==================================================")
    report_lines.append("             INVOICE PROCESSING REPORT            ")
    report_lines.append("==================================================")
    report_lines.append(f"Generated on: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report_lines.append("")
    report_lines.append("--- DATA QUALITY SUMMARY ---")
    report_lines.append(f"Total Invoices Processed : {total_processed}")
    report_lines.append(f"Valid Invoices           : {total_valid}")
    report_lines.append(f"Invoices with Errors     : {len(validation_errors)}")
    report_lines.append("")
    report_lines.append("--- SUMMARY METRICS ---")
    report_lines.append(f"Total Revenue            : ${total_amount:,.2f}")
    report_lines.append(f"Average Invoice Amount   : ${average_amount:,.2f}")
    report_lines.append("")
    report_lines.append("Revenue Breakdown by Status:")
    report_lines.append(f"  Paid    : {paid_count} invoices (${paid_amount:,.2f})")
    report_lines.append(f"  Pending : {pending_count} invoices (${pending_amount:,.2f})")
    report_lines.append(f"  Overdue : {overdue_count} invoices (${overdue_amount:,.2f})")
    report_lines.append("")
    report_lines.append("--- RISK ALERTS ---")
    
    if overdue_invoices_list:
        report_lines.append("Overdue Invoices:")
        for inv in overdue_invoices_list:
            report_lines.append(f"  - {inv['invoice_number']} ({inv['customer']}): ${inv['amount']:,.2f}")
    else:
        report_lines.append("No overdue invoices.")
        
    report_lines.append("")
    if high_value_invoices:
        report_lines.append("High-Value Invoices (> $5,000):")
        for inv in high_value_invoices:
            report_lines.append(f"  - {inv['invoice_number']} ({inv['customer']}): ${inv['amount']:,.2f}")
    else:
        report_lines.append("No high-value invoices.")
        
    report_lines.append("")
    if validation_errors:
        report_lines.append("Validation Errors (Invalid/Missing Data):")
        for err in validation_errors:
            report_lines.append(f"  - {err['invoice_number']}: {', '.join(err['errors'])}")
    else:
        report_lines.append("No invalid data risks.")
        
    report_lines.append("")
    report_lines.append("--- EXTRACTED VALID INVOICES ---")
    for inv in valid_invoices:
        report_lines.append(f"[{inv['invoice_number']}] {inv['date']} | {inv['customer'][:20].ljust(20)} | ${inv['amount']:10,.2f} | {inv['status']}")
        
    report_lines.append("==================================================")
    
    report_text = "\n".join(report_lines)
    
    # 9. Save to invoice_summary.txt
    with open('invoice_summary.txt', 'w', encoding='utf-8') as f:
        f.write(report_text)
        
    # 10. Save validation errors
    with open('validation_report.txt', 'w', encoding='utf-8') as f:
        if validation_errors:
            f.write("VALIDATION ERRORS:\n")
            f.write("=================\n\n")
            for err in validation_errors:
                f.write(f"Invoice: {err['invoice_number']}\n")
                for e in err['errors']:
                    f.write(f"  - {e}\n")
                f.write("\n")
        else:
            f.write("No validation errors found.\n")
            
    # 11. Print the summary report to console
    print(report_text)

if __name__ == '__main__':
    process_invoices()
