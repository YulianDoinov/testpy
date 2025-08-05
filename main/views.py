from django.http import JsonResponse,HttpResponse



def get(request):
    return HttpResponse('hello')
