"""Create an explicitly synthetic warehouse in a fresh database."""
import argparse
from datetime import date, timedelta
from pathlib import Path
from openstockflow.store import Store

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--db",type=Path,default=Path("demo.db"))
    args=parser.parse_args()
    path=args.db
    try:
        path.touch(exist_ok=False)
    except FileExistsError:
        raise SystemExit(f"{path} already exists. No changes were made.")
    s=Store(path)
    d=lambda days:(date.today()-timedelta(days=days)).isoformat()
    fridge=s.add_product("APPL-001","French door refrigerator","Appliances","700",2)
    washer=s.add_product("APPL-002","Front-load washer","Appliances","425",2)
    mattress=s.add_product("MATT-001","Queen hybrid mattress","Mattresses","399",3)
    floor=s.add_product("FLOOR-001","Laminate flooring carton","Flooring","39.99",10)
    dryer=s.add_product("APPL-003","Electric dryer","Appliances","350",2)
    mixer=s.add_product("HOME-001","Stand mixer","Home goods","125",3)
    for pid,qty,cost in [(fridge,4,"240"),(washer,9,"155"),(mattress,12,"130"),(floor,65,"18"),(dryer,5,"125"),(mixer,20,"48")]:
        s.receive(pid,qty,cost,d(14),"SYNTHETIC receipt")
    s.receive(fridge,2,"275",d(11),"SYNTHETIC second receipt lot")
    s.sell(fridge,2,"700","40",d(10),"SYNTHETIC sale")
    s.sell(washer,3,"425","15",d(8),"SYNTHETIC sale")
    s.sell(mattress,3,"399","25",d(6),"SYNTHETIC sale")
    s.writeoff(mattress,1,d(5),"SYNTHETIC damaged unit")
    s.sell(floor,12,"39.99","8",d(4),"SYNTHETIC sale")
    s.sell(fridge,2,"680","40",d(3),"SYNTHETIC sale")
    s.sell(dryer,4,"350","60",d(2),"SYNTHETIC sale")
    s.sell(mixer,7,"125","55",d(1),"SYNTHETIC sale")
    s.sell(washer,4,"425","30",d(0),"SYNTHETIC sale")
    print(f"Created {path} containing synthetic records only.")
if __name__=="__main__": main()
