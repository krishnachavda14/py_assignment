import json
import csv
from datetime import datetime

def load_rates_from_csv(csv_file):
    rates = {}
    
    with open(csv_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            date_str = row['date'].strip()
            product = row['product'].strip()
            rate_str = row['rate'].strip()
            
            if not date_str or not product or not rate_str:
                continue
            
            date_normalized = date_str.replace('/', '-')
            
            try:
                rate = float(rate_str)
                rates[(date_normalized, product)] = rate
            except ValueError:
                continue
    
    return rates


def process_data(json_file, rates_dict):
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    results = []
    
    for item in data:
        date = item['date']
        product = item['product']
        quantity = item['quantity']
        
        rate = rates_dict.get((date, product))
        
        if rate is not None and quantity is not None:
            total_cost = rate * quantity
        else:
            total_cost = None
        
        results.append({
            'date': date,
            'product': product,
            'total_cost': total_cost
        })
    
    return results


def sort_data(rows):
    def get_sort_key(row):
        date_str = row['date']
        total_cost = row['total_cost']
        
        try:
            date_obj = datetime.strptime(date_str, '%Y-%m-%d').date()
        except:
            date_obj = datetime.max.date()
        
        has_cost = 0 if total_cost is not None else 1
        
        cost_value = -total_cost if total_cost is not None else 0
        
        return (has_cost, date_obj, cost_value)
    
    return sorted(rows, key=get_sort_key)


def format_cost(total_cost):
    if total_cost is None:
        return ""
    
    if total_cost == int(total_cost):
        return str(int(total_cost))
    else:
        return str(total_cost)


def write_output_file(rows, output_file):
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write('date|product|total_cost\n')
        
        for row in rows:
            date = row['date']
            product = row['product']
            total_cost_str = format_cost(row['total_cost'])
            
            f.write(f'{date}|{product}|{total_cost_str}\n')


def main():
    data_file = 'data.json'
    reference_file = 'main.csv'
    output_file = 'output.out'
    
    print(f"Done! Check {output_file} for results.")


if __name__ == '__main__':
    main()
