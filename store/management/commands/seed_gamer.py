
from django.core.management.base import BaseCommand
from store.models import Category, Product

class Command(BaseCommand):
    help = "Crea categorías y productos demo enfocados en tecnología gamer."

    def handle(self, *args, **kwargs):
        cats = [
            "Periféricos", "Componentes", "Streaming", "Sillas Gamer",
            "Laptops Gaming", "Consolas y Accesorios"
        ]
        created = {}
        for name in cats:
            c, _ = Category.objects.get_or_create(name=name)
            created[name] = c

        demo_products = [
            ("Teclado Mecánico RGB", 59990, 35, "Switches rojos, anti-ghosting, 100% NKRO", "Periféricos"),
            ("Mouse Gamer 16K DPI", 34990, 50, "Sensor óptico 16.000 DPI, 6 botones programables", "Periféricos"),
            ("Headset 7.1 Surround", 42990, 28, "Micrófono desmontable, compatible PC/PS/Xbox", "Periféricos"),
            ("RTX 4070 SUPER 12GB", 599990, 8, "DLSS 3.5, refrigeración triple fan", "Componentes"),
            ("Ryzen 7 7800X3D", 429990, 12, "8C/16T, 3D V-Cache, AM5", "Componentes"),
            ("Micrófono USB Cardioide", 59990, 22, "Ideal streaming y podcast, brazo incluido", "Streaming"),
            ("Capturadora 4K60", 179990, 6, "HDR10 passthrough, latencia ultra baja", "Streaming"),
            ("Silla Gamer ErgoPro", 229990, 14, "Soporte lumbar 4D, reclinable 165°", "Sillas Gamer"),
            ("Laptop Gaming 15'' RTX 4060", 1099990, 5, "i7 13th, 16GB RAM, 1TB SSD, 144Hz", "Laptops Gaming"),
            ("Control Inalámbrico Pro", 69990, 26, "Bluetooth/2.4GHz, batería 20h", "Consolas y Accesorios"),
        ]

        count_new = 0
        for name, price, stock, desc, cat in demo_products:
            c = created[cat]
            obj, created_flag = Product.objects.get_or_create(
                name=name,
                defaults=dict(price=price, stock=stock, description=desc, category=c)
            )
            if created_flag:
                count_new += 1

        self.stdout.write(self.style.SUCCESS(f"Seed gamer completado. Productos nuevos: {count_new}"))
