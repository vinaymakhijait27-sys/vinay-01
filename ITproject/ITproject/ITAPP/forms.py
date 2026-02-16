from django import forms
from .models import Products

class ProductForm(forms.ModelForm):
    class Meta:
        model = Products
        fields = '__all__'  # Or list the fields manually if you want control

        widgets = {
            'registration_serial_number': forms.TextInput(attrs={
                'placeholder': 'Enter Registration Serial Number'
            }),
            'Username': forms.TextInput(attrs={
                'placeholder': 'Enter Username'
            }),
            'room_no': forms.Textarea(attrs={
                'placeholder': 'Enter Room Number',
                'rows': 2
            }),
            'product_description': forms.Select(),  # Renders dropdown from choices
            'Model_no': forms.Textarea(attrs={
                'placeholder': 'Enter Model Number',
                'rows': 2
            }),
            'product_serial_no': forms.Textarea(attrs={
                'placeholder': 'Enter Product Serial Number',
                'rows': 2
            }),
            'brand_name': forms.Textarea(attrs={
                'placeholder': 'Enter Brand Name',
                'rows': 2
            }),
            'date_of_purchase': forms.DateInput(attrs={
                'type': 'date'
            }),
            'AMC_startdate': forms.DateInput(attrs={
                
                'type': 'date'
            }),
            'AMC_enddate': forms.DateInput(attrs={
                'type': 'date'
            }),
            'MAC_address': forms.Textarea(attrs={
                'placeholder': 'Enter MAC Address',
                'rows': 2
            }),
            'EDR_id': forms.Textarea(attrs={
                'placeholder': 'Enter EDR ID',
                'rows': 2
            }),
            'Remarks': forms.Textarea(attrs={
                'placeholder': 'Any remarks...',
                'rows': 3
            }),
            
            'PR_NO': forms.Textarea(attrs={
                'placeholder': 'Enter the pr.no',
                'rows': 3
            }),
        }
        
        labels= {
             'registration_number':'REGISTRATION NUMBER',
             'Username':'USERNAME',
             'room_no':'Room_no',
             'product_description':'Product Description',
             'product_serial_no':'Product Serial number',
             'brand_name':'Brand Name',
             'date_of_purchase':'Date Of Purchase',
             'AMC_startdate':'AMC startdate',
             'AMC_enddate':'AMC enddate',
             'MAC_address':'MAC_address',
             'EDR_id':'EDR_id',
             'Remarks':'Remarks',
             'PR_NO':'PR.Number',
             'condemnation':'condemnation',
             'warranty':'warranty',
             'year':'year',
             
            }
           
            
                
