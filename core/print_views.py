from django.shortcuts import render, get_object_or_404
from .models import Billing


def print_bill(request, id):
    bill = get_object_or_404(
        Billing.objects.select_related('patient'),
        id=id
    )

    return render(request, 'core/print_bill.html', {
        'bill': bill
    })
