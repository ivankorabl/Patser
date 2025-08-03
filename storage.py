import csv

def save_to_csv(tenders: list, filename='tenders.csv'):
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['number', 'link', 'title', 'buyer', 'date_start', 'date_end']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for tender in tenders:
            writer.writerow(tender)
