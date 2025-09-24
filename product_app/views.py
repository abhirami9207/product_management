from django.shortcuts import render
from . models import reg_table,product_table

# Create your views here.
def index(request):
    return render(request,"index.html")

def reg(request):
    if request.method=="POST":
        firstname=request.POST.get('fn')
        lastname=request.POST.get('ln')
        email=request.POST.get('em')
        password=request.POST.get('pw')
        confirmpassword=request.POST.get('cpw')
        obj=reg_table.objects.create(firstname=firstname,lastname=lastname,email=email,password=password,confirmpassword=confirmpassword)
        if obj:
            return render(request,"login.html")
        else:
            return render(request,"signup.html")
    return render(request,"signup.html")

def log(request):
    if request.method=="POST":
        email=request.POST.get('em')
        password=request.POST.get('pw')
        obj=reg_table.objects.filter(email=email,password=password)
        if obj:
            return render(request,"costumerpage.html")
        elif email=='admin@gmail.com' and password=='123':
            return render(request,"adminpage.html")
        else:
            return render(request,"login.html",{"msg":"invalid input"})

    return render(request,"login.html")

def proadd(request):
    if request.method=="POST":
        productID=request.POST.get('pid')
        productname=request.POST.get('pn')
        category=request.POST.get('ct')
        suppliername=request.POST.get('sn')
        purchaseprice=request.POST.get('pp')
        sellingprice=request.POST.get('sp')
        quantity=request.POST.get('qn')
        discount=request.POST.get('ds')
        obj=product_table.objects.create(productID=productID,productname=productname,category=category,suppliername=suppliername,purchaseprice=purchaseprice,sellingprice=sellingprice,quantity=quantity,discount=discount)
        if obj:
            return render(request,"productadd.html",{"note":"product added successfully"})
        else:
            return render(request,"productadd.html",{"error":"enter product details completely"})
    return render(request,"productadd.html")

def prosearch(request):
    if request.method=="POST":
        productID=request.POST.get('pid')
        obj=product_table.objects.filter(productID=productID)
        if obj:
            for m in obj:
                purchaseprice=m.purchaseprice
                quantity=m.quantity
                sellingprice=m.sellingprice
                discount=m.discount
                totalStockValue=purchaseprice*quantity
                totalSalesValue=sellingprice-(sellingprice*discount/100)*quantity
                profitMargin=totalStockValue-totalSalesValue
                if quantity>100:
                    status='In stock'
                elif quantity>50:
                    status='Low Stock'
                elif quantity<50:
                    status='critical'
                else:
                    status='out of stock'
                return render(request,"productview.html",{"data":obj,"totalStockValue":totalStockValue,"totalSalesValue":totalSalesValue,"status":status,"profitMargin":profitMargin})
            else:
                return render(request,"productsearch.html")
    return render(request,"productsearch.html")

    
        