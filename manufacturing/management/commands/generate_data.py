import random
from datetime import date, timedelta
from decimal import Decimal

from django.core.management.base import BaseCommand
from django.db import transaction

from manufacturing.models import Machine, ProductionRecord, DowntimeRecord


class Command(BaseCommand):
    help = "Generate synthetic manufacturing data for chatbot testing."

    @transaction.atomic
    def handle(self, *args, **kwargs):
        rng = random.Random(42)

        lines = ["Line A", "Line B", "Line C", "Line D", "Line E"]
        products = [
            "Engine Component",
            "Steel Bracket",
            "Gear Assembly",
            "Hydraulic Valve",
            "Metal Housing",
            "Precision Bolt",
            "Bearing Unit",
            "Pump Component",
        ]
        reasons = [
            "Mechanical failure",
            "Scheduled maintenance",
            "Electrical fault",
            "Tool replacement",
            "Material shortage",
            "Sensor malfunction",
        ]

        machines = []

        for i in range(1, 21):
            machine, _ = Machine.objects.update_or_create(
                machine_id=f"M{i:03d}",
                defaults={
                    "name": f"Manufacturing Machine {i}",
                    "production_line": lines[(i - 1) % len(lines)],
                },
            )
            machines.append(machine)

        start_date = date(2026, 1, 1)
        days = 300

        # Replace previously generated records within the demo date range.
        # Existing manually entered records outside this range are retained.
        end_date = start_date + timedelta(days=days - 1)

        ProductionRecord.objects.filter(
            date__range=(start_date, end_date)
        ).delete()

        DowntimeRecord.objects.filter(
            date__range=(start_date, end_date)
        ).delete()

        production_records = []

        for _ in range(5000):
            produced = rng.randint(200, 1500)

            production_records.append(
                ProductionRecord(
                    date=start_date + timedelta(days=rng.randrange(days)),
                    product_name=rng.choice(products),
                    production_line=rng.choice(lines),
                    units_produced=produced,
                    defective_units=rng.randint(0, max(1, int(produced * 0.05))),
                )
            )

        ProductionRecord.objects.bulk_create(
            production_records,
            batch_size=500,
        )

        downtime_records = []

        for _ in range(500):
            downtime_records.append(
                DowntimeRecord(
                    machine=rng.choice(machines),
                    date=start_date + timedelta(days=rng.randrange(days)),
                    downtime_hours=Decimal(
                        str(round(rng.uniform(0.5, 8.0), 2))
                    ),
                    reason=rng.choice(reasons),
                )
            )

        DowntimeRecord.objects.bulk_create(
            downtime_records,
            batch_size=500,
        )

        self.stdout.write(
            self.style.SUCCESS(
                "Synthetic dataset generated successfully!"
            )
        )

        self.stdout.write(
            f"Machines: {Machine.objects.count()}\n"
            f"Production records: {ProductionRecord.objects.count()}\n"
            f"Downtime records: {DowntimeRecord.objects.count()}"
        )