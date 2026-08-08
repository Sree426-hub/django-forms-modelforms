from django.shortcuts import render

# Create your views here.
from app.forms import*
from app.models import*
from django.http import HttpResponse


#----------------DJANGO FORMS------------------#

def insert_topic(request):
    ETDFO=TopicForm()#---Empty Topic Django Form Object---
    d={'ETDFO':ETDFO}
    if request.method=='POST':
        TDFDO=TopicForm(request.POST)#---Tuple Django Form Data Object---
        if TDFDO.is_valid():
            topicname=TDFDO.cleaned_data['topicname']
            TTO=Topic.objects.get_or_create(topic_name=topicname)
            if TTO[1]:
                return HttpResponse('Topic is created')
            else:
                return HttpResponse('Topic is Present')
        else:
            return HttpResponse('invalid data')
    return render(request,'insert_topic.html',d)

def insert_webpage(request):
    EWDFO=WebpageForm()
    d={'EWDFO':EWDFO}
  
    if request.method == 'POST':
        form = WebpageForm(request.POST)
        if form.is_valid():
            topic = form.cleaned_data['topicname']
            name = form.cleaned_data['name']
            url = form.cleaned_data['url']
            mobile = form.cleaned_data['mobile']
            email = form.cleaned_data['email']

            # Save to database
            Webpage.objects.get_or_create(
                topic_name=topic,
                name=name,
                url=url,
                mobile=mobile,
                email=email
            )
            return HttpResponse()
        else:
            return HttpResponse('Invalid data')
    else:
        form = WebpageForm()
    return render(request,'insert_webpage.html',d)

def insert_accessrecord(request):
    EADFO=AccessRecordForm(request.POST)
    d={'EADFO':EADFO}
    if request.method=='POST':
        form=AccessRecordForm(request.POST)
        if form.is_valid():
            name=form.cleaned_data['name']
            author=form.cleaned_data['author']
            date=form.cleaned_data['date']
            AccessRecord.objects.get_or_create(
                name=name,
                author=author,
                date=date
            )
            return HttpResponse('Accessrecord is created successfully')
        else:
            return HttpResponse('Invalid Data')
    else:
        form = AccessRecordForm()
    return render(request,'insert_accessrecord.html',d)



#-----------MODEL FORMS---------------------#

def topic_insert_by_mf(request):
    ETMFO=TopicModelForm()
    d={'ETMFO':ETMFO}
    if request.method=='POST':
        TMFDO=TopicModelForm(request.POST)
        if TMFDO.is_valid():
            TMFDO.save()
            return HttpResponse('created')
        else:
            return HttpResponse('Invalid')
    return render(request,'topic_insert_by_mf.html',d)

def webpage_insert_by_mf(request):
    EWMFO=WebpageModelForm()
    d={'EWMFO':EWMFO}
    if request.method=='POST':
        WMFDO=WebpageModelForm(request.POST)
        if WMFDO.is_valid():
            WMFDO.save()
            return HttpResponse('created')
        else:
            return HttpResponse('Invalid')
    return render(request,'webpage_insert_by_mf.html',d)

def accessrecord_insert_by_mf(request):
    EARMFO=AccessRecordModelForm()
    d={'EARMFO':EARMFO}
    if request.method=='POST':
        ARMFDO=AccessRecordModelForm(request.POST)
        if ARMFDO.is_valid():
            ARMFDO.save()
            return HttpResponse('created')
        else:
            return HttpResponse('Invalid')
    return render(request,'accessrecord_insert_by_mf.html',d)