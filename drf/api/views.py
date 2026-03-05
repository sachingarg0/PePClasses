from django.shortcuts import render
from .models import User
from .serializers import UserSerializer
from rest_framework.renderers import JSONRenderer
from django.http import HttpResponse
import io
from rest_framework.parsers import JSONParser
from django.views.decorators.csrf import csrf_exempt
from django.views import View
from django.utils.decorators import method_decorator

@method_decorator(csrf_exempt,name='dispatch')
class user_data(View):

    def get(self,request,*args,**kwargs):
        id  = request.GET.get('id',None)
        if id is not None:
            usr = User.objects.get(id=id)
            serializer = UserSerializer(usr)
            json_data = JSONRenderer().render(serializer.data)
            return HttpResponse(json_data,content_type='application/json')
        usr = User.objects.all()
        serializer = UserSerializer(usr,many=True)
        json_data = JSONRenderer().render(serializer.data)
        return HttpResponse(json_data,content_type='application/json')

    def post(self,request,*args,**kwargs):
        json_data = request.body
        stream = io.BytesIO(json_data)
        pytondata = JSONParser().parse(stream)
        serializer = UserSerializer(data = pytondata)
        if serializer.is_valid():
            serializer.save()
            res = {'msg':'User Created...!!'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data,content_type = 'application/json')
        json_data = JSONRenderer().render(serializer.errors)
        return HttpResponse(json_data,content_type = 'application/json')

    def put(self,request,*args,**kwargs):
        json_data = request.body
        stream = io.BytesIO(json_data)
        pytondata = JSONParser().parse(stream)
        id = pytondata.get('id')
        usr = User.objects.get(id=id)
        serializer = UserSerializer(usr,data = pytondata)
        if serializer.is_valid():
            serializer.save()
            res = {'msg':'User Updated...!!'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data,content_type = 'application/json')
        json_data = JSONRenderer().render(serializer.errors)
        return HttpResponse(json_data,content_type = 'application/json')

    def patch(self,request,*args,**kwargs):
        json_data = request.body
        stream = io.BytesIO(json_data)
        pytondata = JSONParser().parse(stream)
        id = pytondata.get('id')
        usr = User.objects.get(id=id)
        serializer = UserSerializer(usr,data = pytondata,partial= True)
        if serializer.is_valid():
            serializer.save()
            res = {'msg':'User Updated...!!'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data,content_type = 'application/json')
        json_data = JSONRenderer().render(serializer.errors)
        return HttpResponse(json_data,content_type = 'application/json')
    
    def delete(self,request,*args,**kwargs):
        json_data = request.body
        stream = io.BytesIO(json_data)
        pytondata = JSONParser().parse(stream)
        id = pytondata.get('id')
        usr = User.objects.get(id=id)
        usr.delete()
        res = {'msg':'User Deleted...!!'}
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data,content_type = 'application/json')

