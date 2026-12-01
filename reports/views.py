from django.shortcuts import render, redirect
from django.conf import settings

from database import(
    initialize_database,
    add_item,
    search_items,
    DB_NAME,
)

REPORT_DB = settings.BASE_DIR / DB_NAME

# Display and search existing reports
def report_list(request):
    initialize_database(REPORT_DB)

    keyword = request.GET.get("q","").strip()
    report_type = request.GET.get("type", "")

    items = search_items(keyword, REPORT_DB)

    if report_type in ("Lost", "Found"):
        items = [
            item for item in items
            if item["type"] == report_type
        ]

    items.sort(key=lambda item: item["id"], reverse=True)

    return render(request, "reports/report_list.html", {
        "items": items,
        "keyword": keyword,
        "report_type": report_type,
    })

# Submit a new lost or found item
def submit_report(request):
    initialize_database(REPORT_DB)

    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        description = request.POST.get("description", "").strip()
        location = request.POST.get("location", "").strip()
        item_type = request.POST.get("type", "")

        try:
            add_item(
                name,
                description,
                location,
                item_type,
                db_name=REPORT_DB,
            )

            return redirect("reports:report_list")

        except ValueError as error:
            return render(request, "reports/submit_report.html", {
                "error": str(error),
                "form_data": request.POST,
            })

    return render(request, "reports/submit_report.html")

