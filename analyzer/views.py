from django.shortcuts import render
from .forms import TextForm

def index(request):
    result = None
    if request.method == "POST":
        form = TextForm(request.POST)

        if form.is_valid():
            text = form.cleaned_data.get("text")

            ln = len(text)
            c_w = len(text.split())
            rd_t = round(c_w/3)

            result = {
                "length": ln,
                "words" : c_w,
                "read_time": rd_t,
            }

    return render(request=request, template_name="site.html", context=
                  {"form": form,
                   "result": result})   