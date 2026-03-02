from django.db import connection
from rest_framework.views import APIView
from rest_framework.response import Response
from .permissions import IsOrgAdmin
# Create your views here.


class MonthlyReport(APIView):
    permission_classes = [IsOrgAdmin]

    def get(self, request):
        with connection.cursor() as cursor:
            cursor.execute(
                """ SELECT SUM(total_payment) FROM claim_payment P JOIN claim_claim C ON P.claim_id == C.id WHERE C.claim_status == 'C' """
            )
            columns = [col[0] for col in cursor.description]
            rows = cursor.fetchall()
        data = [
            dict(zip(columns, row))
            for row in rows
        ]
        return Response(data)
