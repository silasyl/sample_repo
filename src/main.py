from processor import OrderProcessor

def run_service():
    processor = OrderProcessor(tax_rate=0.10) # 10% imposto
    
    cart = [
        {"name": "Item A", "price": 100},
        {"name": "Item B", "price": "50"},
    ]
    
    print("Iniciando processamento...")
    final_value = processor.calculate_total(cart)
    print(f"Total calculado: {final_value}")

if __name__ == "__main__":
    run_service()