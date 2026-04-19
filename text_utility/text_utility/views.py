#I have Created this website this file_Raghuveer
from itertools import count
from string import punctuation

from django.http import HttpResponse
from django.shortcuts import render
from django.template.defaultfilters import default

# def ex1(request):
#     s= ["<h1>Code With Harry</h1><a href='https://www.codewithharry.com/courses/the-ultimate-job-ready-data-science-course?gad_source=1&gad_campaignid=22796777913&gbraid=0AAAAAqQsM_0loX1lUAHFL0w_Ozye1nBSz&gclid=(CjwKCAjw14zPBhAuEiwAP3-Eb2VfRMEC3EoObATZL_8GUiJHesnNQLVwWiik5UJlq4R94jQKliwiNRoC_T8QAvD_BwE0'>code with harry</a>",
#     "<h1>Google </h1><a href='https://www.google.com/'>Google</a><br>",
#     "<h1>Facebook</h1><a href='https://www.facebook.com/'>FaceBook</a><br>",
#     "<h1>Instagram</h1><a href='https://www.instagram.com/accounts/login/?hl=en'>Instagram</a>",
#     ]
#     return HttpResponse(s)

# code 6
# def index(request):
#     return HttpResponse("<a href='https://www.google.com/search?q=codewithharry&sca_esv=66df0cea068f4c14&rlz=1C1YTUH_enIN1091IN1091&aep=48&prmd=ivns&sxsrf=ANbL-n7_prd9khLVxB49iFI3luzKybMkpQ:1776326575770&source=lnms&sa=X&ved=2ahUKEwiK7raU9PGTAxX3gK8BHVRoLxAQ0pQJegQIBRAI&biw=1536&bih=730&dpr=1.25'>CodeWithHarry</a>")
# def about(request):
#     return HttpResponse("This is About Function")
def index(request):
    params = {'name':'Raghuveeer','place':'Bengaluru'}
    return render(request,'index.html',params)
# def rvmpunc(request):
#     djtext=request.GET.get('text','default')
#     print(djtext)
#     return HttpResponse("Remove Punc")
# def capfirst(request):
#     return HttpResponse("Capitalize <a href='/'>Back</a>")
def analyze(request):
    djtext=request.POST.get('text','default')
    rvmpunc=request.POST.get('rvmpunc','off')
    fullcap=request.POST.get('fullcap','off')
    newlines=request.POST.get('newlines','off')
    spaceremover=request.POST.get('spaceremover','off')
    charcount=request.POST.get('charcount','off')
    print(rvmpunc)
    print(djtext)
    analyzed=djtext
    if rvmpunc=='on':
        punctuation='''.,?!:;—-[ ]{ }( )'" "…/\&*#@'''
        analyzed=""
        for char in djtext:
            if char not in punctuation:
                analyzed=analyzed+char

        params={'purpose':'removed Punctuation','analyzed_text':analyzed}
        djtext=analyzed
        # return render(request,'analyze.html',params)

    if (newlines=='on'):
        analyzed=""
        for char in djtext:
            if char!='\n' and char!="\r":
                analyzed=analyzed+char

        params = {'purpose': 'New Line Changed', 'analyzed_text': analyzed}
        djtext = analyzed
        # return render(request, 'analyze.html', params)

    if (fullcap=='on'):
        analyzed=""
        for char in djtext:
            analyzed=analyzed + char.upper()

        params = {'purpose': 'fullcap', 'analyzed_text': analyzed}
        djtext = analyzed
        # return render(request, 'analyze.html', params)
    elif (charcount=='on'):
        analyzed=""
        count=len(djtext)

        params = {'purpose': 'charcount', 'analyzed_text':count}
        return render(request, 'analyze.html',params)

    if(spaceremover=="on"):
        for index,char in enumerate(djtext):
            if djtext[index]==" " and djtext[index+1]==" ":
                pass
            else:
                analyzed=analyzed+char
        params = {'purpose': 'spaceremover', 'analyzed_text': analyzed}
        djtext = analyzed
    if(rvmpunc!='on' and newlines!='on' and fullcap!='on' and charcount!='on' and spaceremover!='on'):
        return HttpResponse("Please Enter a Options")
    return render(request, 'analyze.html', params)


