import argparse
from parse import parse_tenders
from storage import save_to_csv
import os

def main():
    parser = argparse.ArgumentParser(description="Парсер тендеров с b2b-center.ru")
    parser.add_argument('--max', type=int, default=100, help='Максимальное количество тендеров')
    parser.add_argument('--output', type=str, default='tenders.csv', help='Имя файла для сохранения (csv или db)')
    args = parser.parse_args()

    print(f"Парсим до {args.max} тендеров...")
    tenders = parse_tenders(limit=args.max)

    if args.output.endswith('.csv'):
        save_to_csv(tenders, filename=args.output)
        print(f"Данные сохранены в CSV файл: {args.output}")
    else:
        print("Ошибка: расширение файла должно быть .csv")

if __name__ == "__main__":
    main()
