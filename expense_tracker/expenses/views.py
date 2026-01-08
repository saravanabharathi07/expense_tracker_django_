from django.shortcuts import render
import pandas as pd

from django.http import HttpResponse
from django.db.models import Sum

from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import action

from .models import Expense
from .serializers import ExpenseSerializer


class ExpenseViewSet(viewsets.ModelViewSet):
    queryset = Expense.objects.all()
    serializer_class = ExpenseSerializer

    @action(detail=False, methods=['get'])
    def summary_by_category(self, request):
        summary = (
            Expense.objects
            .values('category')
            .annotate(total_amount=Sum('amount'))
        )
        return Response(summary)

    @action(detail=False, methods=['get'])
    def export_excel(self, request):
        expenses = Expense.objects.all().values()
        df = pd.DataFrame(expenses)

        response = HttpResponse(
            content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        )
        response['Content-Disposition'] = 'attachment; filename=expenses.xlsx'

        df.to_excel(response, index=False)
        return response
