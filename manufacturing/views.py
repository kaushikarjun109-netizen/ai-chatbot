from datetime import datetime
import re

from django.db.models import Sum
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_POST

from .models import Machine, ProductionRecord, DowntimeRecord


@ensure_csrf_cookie
def chat_page(request):
    return render(request, "manufacturing/chat.html")


@require_POST
def chat_api(request):
    question = request.POST.get("message", "").strip().lower()

    if not question:
        return JsonResponse(
            {"answer": "Please enter a question."},
            status=400,
        )

    # Defect rate must be checked before defective units
    if "defect rate" in question or "defective rate" in question:
        totals = ProductionRecord.objects.aggregate(
            produced=Sum("units_produced"),
            defective=Sum("defective_units"),
        )

        produced = totals["produced"] or 0
        defective = totals["defective"] or 0

        if produced == 0:
            answer = "No production data is available."
        else:
            rate = defective / produced * 100
            answer = f"Overall defect rate: {rate:.2f}%."

        return JsonResponse({"answer": answer})

    # Production, optionally for a specific date
    if any(word in question for word in ["production", "produced", "units"]):
        date_match = re.search(
            r"\b(\d{1,2})\s+([a-zA-Z]+)\s+(\d{4})\b",
            question,
        )

        if date_match:
            day, month_name, year = date_match.groups()
            requested_date = None

            for date_format in ("%d %B %Y", "%d %b %Y"):
                try:
                    requested_date = datetime.strptime(
                        f"{day} {month_name} {year}",
                        date_format,
                    ).date()
                    break
                except ValueError:
                    continue

            if requested_date is None:
                return JsonResponse({
                    "answer": "Please provide a valid date, such as 20 October 2026."
                })

            total = ProductionRecord.objects.filter(
                date=requested_date
            ).aggregate(total=Sum("units_produced"))["total"] or 0

            return JsonResponse({
                "answer": (
                    f"Total production on "
                    f"{requested_date.strftime('%d %B %Y')}: {total} units."
                )
            })

        total = ProductionRecord.objects.aggregate(
            total=Sum("units_produced")
        )["total"] or 0

        return JsonResponse({
            "answer": f"Total units produced across all recorded data: {total}."
        })

    # Total defective units
    if any(word in question for word in ["defect", "defective", "rejected"]):
        total = ProductionRecord.objects.aggregate(
            total=Sum("defective_units")
        )["total"] or 0

        return JsonResponse({
            "answer": f"Total defective units: {total}."
        })

    # Total machine downtime
    if "downtime" in question:
        total = DowntimeRecord.objects.aggregate(
            total=Sum("downtime_hours")
        )["total"] or 0

        return JsonResponse({
            "answer": f"Total recorded downtime: {total} hours."
        })

    # Registered machines
    if "machine" in question:
        machines = Machine.objects.all()

        if not machines.exists():
            answer = "No machines have been registered yet."
        else:
            names = ", ".join(
                f"{machine.machine_id} ({machine.name})"
                for machine in machines
            )
            answer = f"Registered machines: {names}."

        return JsonResponse({"answer": answer})

    # Unsupported questions
    return JsonResponse({
        "answer": (
            "I can answer questions about production, defect rates, "
            "defective units, machine downtime, and registered machines."
        )
    })