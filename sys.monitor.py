import psutil
import time
import os

def clear_screen():
    # Terminalni tozalash (Windows uchun 'cls', Mac/Linux uchun 'clear')
    os.system('cls' if os.name == 'nt' else 'clear')

def monitor():
    print("--- SYSTEM SENTINEL v1.0 ---")
    print("Kuzatuv boshlandi. To'xtatish uchun: Ctrl + C")
    time.sleep(2)

    try:
        while True:
            clear_screen()
            # CPU yuklamasi
            cpu_usage = psutil.cpu_percent(interval=1)
            
            # Operativ xotira (RAM)
            memory = psutil.virtual_memory()
            
            # Disk haqida ma'lumot
            disk = psutil.disk_usage('/')

            print(f"Time: {time.strftime('%H:%M:%S')}")
            print("-" * 30)
            print(f"PROTSESSOR (CPU): {cpu_usage}%")
            print(f"OPERATIV XOTIRA (RAM): {memory.percent}% ishlatilmoqda")
            print(f"DISK (C:): {disk.percent}% to'lgan")
            print("-" * 30)

            # MUHIM: Ogohlantirish tizimi
            if cpu_usage > 80:
                print("⚠️ DIQQAT: CPU yuklamasi juda yuqori!")
            
            if memory.percent > 90:
                print("⚠️ DIQQAT: RAM to'lib bormoqda! Kompyuter qotishi mumkin.")

            time.sleep(1) # Har bir soniyada yangilanadi

    except KeyboardInterrupt:
        print("\nMonitoring to'xtatildi.")
        input("Yopish uchun Enter bosing...")

if __name__ == "__main__":
    monitor()