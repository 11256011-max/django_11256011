from django.http import HttpResponse

def whoami(request):
    html = """<pre style="font-size:20px; line-height:1.6">
台北商業大學
五專資管科
{11256011}
{林禹丞}
</pre>"""
    return HttpResponse(html, content_type="text/html; charset=utf-8")

