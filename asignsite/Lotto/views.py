from django.utils import timezone

from django.shortcuts import render
from django.http import HttpResponse
from .models import LottoHistory
# Create your views here.
import random

ltnum = range(1,46)
winningNums = random.sample(ltnum,6)
while len(set(winningNums)) != 6:
    winningNums = random.sample(ltnum,6)

winningNums.sort()

def index(request):
    global winningNums, ltnum
    selectedNums = []
    result = ""
    msg = ""

    if request.method == 'POST':
        if request.POST.get('button') == 'select':
            selectedNums = [int(request.POST.get('num1')),
                            int(request.POST.get('num2')),
                            int(request.POST.get('num3')),
                            int(request.POST.get('num4')),
                            int(request.POST.get('num5')),
                            int(request.POST.get('num6')),
                            ]
            
        elif request.POST.get('button') == 'auto':
            while len(set(selectedNums)) != 6:
                selectedNums = random.sample(ltnum,6)

        selectedNums.sort()
        if selectedNums == winningNums:
            result = "당첨"
            msg = "당첨되었습니다. 축하드립니다."
        else:
            result = "낙첨"
            msg = "낙첨되었습니다. 다시 도전해주세요."

        if len(set(selectedNums)) != 6:
            result = "중복"
            msg = "중복된 숫자가 있습니다. 다시 선택해주세요."
            selectedNums = []
        
        LottoHistory.objects.create(
            selectedNumvers=str(selectedNums),
            winningNumvers=str(winningNums),
            result=result,
            createdat=timezone.now(),
        )
        
        print(winningNums)
        print(selectedNums, msg)

    return render(request, "Lotto/index.html", {"ltnum":ltnum,
                                                "selectedNums":selectedNums,
                                                "winningNums":winningNums,
                                                "msg":msg,})
