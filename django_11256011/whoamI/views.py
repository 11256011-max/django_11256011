from django.http import HttpResponse

def whoamI(request):
    return HttpResponse(
        "<pre style='font-size:20px;line-height:1.6'>「台北商業大學\n五專資管科\n{11256011}\n{林禹丞}」</pre>",
        content_type="text/html; charset=utf-8",
    )
