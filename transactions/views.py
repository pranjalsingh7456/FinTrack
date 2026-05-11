from django.http import HttpResponse

def transaction_list(request):
    return HttpResponse("All Transactions")

def transaction_detail(request, id):
    return HttpResponse(f"Transaction ID: {id}")