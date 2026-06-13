from backend.database.connection import init_db, get_db
from backend.database.models import Product

def seed_data():
    """add test products"""
    db=get_db()
    
    # ვამოწმებთ, უკვე არის თუ არა პროდუქტები ბაზაში
    if db.query(Product).count() == 0:
        laptop = Product(name="MacBook Pro 14", stock_quantity=25, critical_threshold=5, price=2500.0)
        phone = Product(name="iPhone 15 Pro", stock_quantity=40, critical_threshold=8, price=1200.0)
        monitor = Product(name="Dell UltraSharp 27", stock_quantity=4, critical_threshold=5, price=600.0) # სპეციალურად კრიტიკულ ზღვარზე ნაკლები
        
        db.add_all([laptop, phone, monitor])
        db.commit()
        print("✅ Test Products are added")
    else:
        print("ℹ️ Base is already full")

if __name__ == "__main__":
    print("🚀 VistaMetrics Flow Initialization..")
    init_db()     # ქმნის ფაილს 'vistametrics_flow.db'
    seed_data()   # ამატებს პროდუქტებს
    print("🎉 base of base is working!")