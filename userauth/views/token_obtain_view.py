from rest_framework.views import APIView
from rest_framework.response import Response
from userauth.serializers.token_obtain import MyTokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView

class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer

    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = {
            "access": serializer.validated_data['access'],
            "refresh": serializer.validated_data['refresh'],
            "role": serializer.user.role,
            "email": serializer.user.email
        }
        return Response(data)