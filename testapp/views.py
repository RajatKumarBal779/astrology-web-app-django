from django.shortcuts import render
import datetime,random
# Create your views here.
def results_view(request):
    msg_list=[
        'The golden days ahead.',
        'Better to sleep more time even in classroom.',
        'Tomorrow will be the best day of your life.',
        'Very soon you will get a job.',
        'Tomorrow is the perfect day to propose your GF.'
    ]
    names_list=['Deepika','Kareena','Sarita','Simran','Ritika','Radhika','Lilly','Rima']
    time=datetime.datetime.now()
    h=int(time.strftime('%H'))
    if h<=12:
        s='Good Morning.'
    elif h<16:
        s='Good Afternoon.'
    elif h<21:
        s='Good Evening.'
    else:
        s='Good Night.'
    name=random.choice(names_list)
    msg=random.choice(msg_list)
    my_dict={'time':time,'name':name,'msg':msg,'wish':s}
    return render(request,template_name='testapp/results.html',context=my_dict)