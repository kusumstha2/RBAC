from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from userauth.serializers import UserCreateSerializer
from common.permissions import IsAdminUser
from common.services import create_user_account


class UserCreateAPIView(APIView):
    permission_classes = [IsAdminUser]

    def post(self, request):
        serializer = UserCreateSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)

        user = create_user_account(serializer.validated_data)

        response_data = {
            "message": "User created successfully",
            "data": {
                "id": user.id,
                "email": user.email,
                "role": user.role,
                "phone_number": user.phone_number,
                "is_active": user.is_active,
                "created_at": user.created_at,
            },
        }

        return Response(
            response_data,
            status=status.HTTP_201_CREATED,
        )