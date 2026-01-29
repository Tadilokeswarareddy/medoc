from rest_framework.views import APIView
from rest_framework import generics
from rest_framework.response import Response
from rest_framework import status

from .models import Doctor, TimeSlot, Token
from .serializers import TokenSerializer,DoctorSerializer

PRIORITY_MAP = {
    "emergency": 1,
    "paid": 2,
    "followup": 3,
    "online": 4,
    "walkin": 5
}

class DoctorView(generics.ListCreateAPIView):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer

class DoctorDetailview(generics.RetrieveUpdateDestroyAPIView):
    queryset = Doctor
    serializer_class = DoctorSerializer

class CreateTokenAPIView(APIView):
    serializer_class = TokenSerializer

    def get(self, request):
        serializer = TokenSerializer()
        return Response(serializer.data)

    def post(self, request):
        serializer = TokenSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        doctor_id = serializer.validated_data["doctor_id"]
        slot_id = serializer.validated_data["slot_id"]
        patient_name = serializer.validated_data["patient_name"]
        source_type = serializer.validated_data["source_type"]

        priority = PRIORITY_MAP.get(source_type, 5)
        slot = TimeSlot.objects.get(id=slot_id)

        active_tokens = Token.objects.filter(
            time_slot=slot,
            status='active'
        ).count()

        if active_tokens < slot.max_capacity:
            token_number = active_tokens + 1
        else:
            if source_type == 'emergency':
                token_number = active_tokens + 1
            else:
                return Response(
                    {"message": "Slot is full"},
                    status=status.HTTP_400_BAD_REQUEST
                )

        token = Token.objects.create(
            doctor_id=doctor_id,
            time_slot=slot,
            patient_name=patient_name,
            token_number=token_number,
            source_type=source_type,
            priority=priority
        )

        return Response(
            TokenSerializer(token).data,
            status=status.HTTP_201_CREATED
        )


class CancelTokenAPIView(APIView):

    def post(self, request):
        token_id = request.data.get("token_id")

        try:
            token = Token.objects.get(id=token_id)
            token.status = 'cancelled'
            token.save()

            return Response({"message": "Token cancelled"})
        except Token.DoesNotExist:
            return Response({"message": "Token not found"}, status=404)


class NoShowAPIView(APIView):

    def post(self, request):
        token_id = request.data.get("token_id")

        try:
            token = Token.objects.get(id=token_id)
            token.status = 'no_show'
            token.save()

            return Response({"message": "Marked as no show"})
        except Token.DoesNotExist:
            return Response({"message": "Token not found"}, status=404)


class SlotStatusAPIView(APIView):

    def get(self, request, slot_id):
        slot = TimeSlot.objects.get(id=slot_id)

        total = slot.max_capacity
        used = Token.objects.filter(time_slot=slot, status='active').count()

        return Response({
            "slot": str(slot),
            "total_capacity": total,
            "used": used,
            "available": total - used
        })
    

