from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    html_content = """
    <p style="color: blue; font-size: 50px; font-weight: bold;">Я ледь це зробила, клятий гіт</p>
    """
    return HttpResponse(html_content)