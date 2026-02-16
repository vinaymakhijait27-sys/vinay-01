from django.db import models

# Create your models here.

class login(models.Model):
    username = models.CharField(max_length=150)
    password = models.CharField(max_length=128)

class Products(models.Model):
    product_choices=[
        ('desktop','Desktop'),
        ('All-in-one','All-In-One'),
        ('Laser Printer','Laser Printer'),
        
    ]
    condemnation_choices=[
        ('condemnation','condemnation'),
        ('AMC','AMC'),
        
        
    ]
    
    warranty_choices=[
        ('yes','yes'),
        ('no','no'),
        
    ]
    registration_number = models.CharField(max_length=50,primary_key=True)
    Username=models.CharField((""), max_length=50,blank=True)
    room_no=models.CharField(max_length=50,blank=True)
    product_description=models.CharField((""), max_length=50,choices=product_choices)
    Model_no=models.CharField(max_length=50,blank=True)
    product_serial_no=models.CharField(max_length=50,blank=True)
    brand_name=models.CharField(max_length=50,blank=True)
    date_of_purchase=models.DateField((""), auto_now=False, auto_now_add=False,blank=True)
    AMC_startdate=models.DateField((""), auto_now=False, auto_now_add=False,blank=True)
    AMC_enddate=models.DateField((""), auto_now=False, auto_now_add=False,blank=True)
    MAC_address=models.CharField(max_length=50,null=True)
    EDR_id=models.CharField(max_length=50,blank=True)
    Remarks=models.CharField(max_length=50,blank=True)
    PR_NO=models.CharField(max_length=20,blank=True)
    condemnation=models.CharField(max_length=20,choices=condemnation_choices)
    warranty=models.CharField(max_length=8,choices=warranty_choices)
    year=models.CharField(max_length=12,blank=True) 
    
    class Meta:
        db_table = "itproducts"   # 👈 custom table name
   
    
    
    
class Computer(models.Model):
    STATUS_CHOICES = [
        ('working', 'Under AMC'),
        ('repair', 'Out of AMC'),
    ]
    
    asset_id = models.CharField(max_length=50, unique=True)  # Unique asset tag
    brand = models.CharField(max_length=50, blank=True, null=True)
    model = models.CharField(max_length=50, blank=True, null=True)
    purchase_date = models.DateField(blank=True, null=True)
    location = models.CharField(max_length=100, blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='working')
    
    def __str__(self):
        return f"{self.asset_id} - {self.status}"
    
    