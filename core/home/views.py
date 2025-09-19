from django.shortcuts import render

from django.http import HttpResponse

def home (request):
    peoples = [
        {'name':'Abhijeet Gupta', 'age': 25},
        {'name':'Rohan Sharma', 'age': 23},
        {'name':'Vicky Kaushal', 'age': 17}
    ]

    vegetables=[
       'Potato','Tomato','Pumpkin'
    ]

    text = """ 
        Lorem ipsum dolor sit amet consectetur adipisicing elit. Deleniti vitae exercitationem praesentium repellendus, molestiae consectetur quisquam incidunt sapiente, voluptatem repellat ipsam deserunt unde dolore debitis atque illo! Reiciendis omnis obcaecati corrupti veritatis quis ab. Non ipsa officia esse ullam nihil distinctio magnam consectetur soluta sint earum, pariatur enim vel similique hic illo, laudantium est quis dolore unde cumque dolorem doloremque quam explicabo ratione! Tempore natus quidem possimus quisquam quia, maxime sunt veritatis, hic ea ipsam autem pariatur. Quidem similique aspernatur molestias, id iste dolor voluptates ea minus odio fuga provident quo. Architecto ut dolorum ducimus, aliquam dolorem qui tempora adipisci?
    """
         
    for people in peoples:
     print(people)

    return render(request,"home/index.html",context={'peoples':peoples,'text':text,'vegetables':vegetables})

def success_page(request):
    return HttpResponse("<h1>Success Page</h1>")

def about(request):
   context= {'page':'About'}
   return render(request,"home/about.html",context)

def contact(request):
   context= {'page':'Contact'}
   return render(request,"home/contact.html",context)
