from parse import parse_tenders
from storage import save_to_csv

if __name__ == "__main__":
    tenders = parse_tenders(limit=5)
    for tender in tenders:
        print(tender)
    save_to_csv(tenders)
    print("Данные сохранены в tenders.csv")
