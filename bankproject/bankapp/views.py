from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import BankAccount
from .serializers import BankAccountSerializer
from django.contrib.auth.models import User
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from django.views.decorators.csrf import csrf_exempt
from rest_framework.permissions import AllowAny
from rest_framework.decorators import api_view, permission_classes
from rest_framework.decorators import authentication_classes, permission_classes
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from .models import BankAccount

from decimal import Decimal


# @csrf_exempt
@api_view(['POST'])
@permission_classes([AllowAny])
def register_api(request):
    username = request.data.get('username')
    password = request.data.get('password')

    if User.objects.filter(username=username).exists():
        return Response({"error": "Username already exists"}, status=400)

    user = User.objects.create_user(username=username, password=password)
    token = Token.objects.create(user=user)

    return Response({
        "message": "User created successfully",
        "token": token.key
    }, status=201)



@api_view(['POST'])
@permission_classes([AllowAny])
def login_api(request):
    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(username=username, password=password)

    if user is None:
        return Response({"error": "Invalid credentials"}, status=400)

    token, created = Token.objects.get_or_create(user=user)

    return Response({
        "message": "Login successful",
        "token": token.key
    }, status=200)




@api_view(['POST'])
@permission_classes([IsAuthenticated])
def check_balance(request):
    account_number = request.data.get('account_number')

    try:
        account = BankAccount.objects.get(
            account_number=account_number,
            user=request.user
        )
    except BankAccount.DoesNotExist:
        return Response({"error": "Account not found"}, status=404)

    return Response({
        "account_number": account.account_number,
        "balance": account.balance
    })






@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_account(request):
    user = request.user
    account_number = request.data.get('account_number')

    if not account_number:
        return Response({"error": "Account number is required"}, status=400)

    # Check uniqueness
    if BankAccount.objects.filter(account_number=account_number).exists():
        return Response({"error": "Account number already exists"}, status=400)

    account = BankAccount.objects.create(
        user=user,
        account_number=account_number
    )

    return Response({
        "message": "Account created successfully",
        "account_number": account.account_number,
        "balance": account.balance
    }, status=201)


from decimal import Decimal

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def deposit(request):
    account_number = request.data.get('account_number')
    amount = request.data.get('amount')

    if not account_number or not amount:
        return Response({"error": "Account number and amount required"}, status=400)

    account_number = account_number.strip()

    try:
        amount = Decimal(amount)
    except:
        return Response({"error": "Invalid amount"}, status=400)

    try:
        account = BankAccount.objects.get(
            account_number=account_number,
            user=request.user
        )
    except BankAccount.DoesNotExist:
        return Response({"error": "Account not found"}, status=404)

    account.balance += amount
    account.save()

    return Response({
        "message": "Deposit successful",
        "new_balance": account.balance
    })






@api_view(['POST'])
@permission_classes([IsAuthenticated])
def withdraw(request):
    account_number = request.data.get('account_number')
    amount = request.data.get('amount')

    if not account_number or not amount:
        return Response({"error": "Account number and amount required"}, status=400)

    account_number = account_number.strip()

    try:
        amount = Decimal(amount)
    except:
        return Response({"error": "Invalid amount"}, status=400)

    try:
        account = BankAccount.objects.get(
            account_number=account_number,
            user=request.user
        )
    except BankAccount.DoesNotExist:
        return Response({"error": "Account not found"}, status=404)

    if account.balance < amount:
        return Response({"error": "Insufficient balance"}, status=400)

    account.balance -= amount
    account.save()

    return Response({
        "message": "Withdrawal successful",
        "new_balance": account.balance
    })








@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def dashboard_api(request):
    return Response({
        "message": f"Welcome {request.user.username}",
    })



from django.shortcuts import render

def register_page(request):
    return render(request, 'register.html')

def login_page(request):
    return render(request, 'login.html')

def dashboard_page(request):
    return render(request, 'dashboard.html')


def create_page(request):
    return render(request, 'create.html')

def deposit_page(request):
    return render(request, 'deposit.html')

def withdraw_page(request):
    return render(request, 'withdraw.html')

def balance_page(request):
    return render(request, 'checkbalance.html')
