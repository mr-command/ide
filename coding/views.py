from django.shortcuts import render 
import subprocess
def home(request):
    return render(request,'index.html')

def compile(request):
    try:
        output = ""
        code = request.GET.get('textarea','')
        result = subprocess.run(
            ['python3','-c',code],
            capture_output=True,
            timeout=5,
            text=True),
        
        output = result[0].stdout
    except:
        output = "something went wrong! pls try with another code"

    return render(request , "compile.html",{'output':output})
    
