
from django.shortcuts import render



def index(request):
    context={"name":"mariya"}
    return render(request,"index.html",context)


def analayse(request):
    if request.method=="GET":
        text=request.GET.get('text',"")
        
        removepun=request.GET.get('checkbox',"off")
        capital_option = request.GET.get('capital_option', 'off') 

        pun="""!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~"""
        
        anaysed=text

        if removepun =='on':
            anaysed="".join(char for char in text if char not in pun)


        if capital_option=='on':
            anaysed=anaysed.upper()


        context={
            "anaysed":anaysed
        }
        

    return render(request,"analayse.html",context)



