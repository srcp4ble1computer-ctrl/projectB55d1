from django import forms 

from .models import product ,shop,student,profile,Comment

class productForm(forms.ModelForm):
    class Meta:
        model=product
        exclude=['us']
        # fields='__all__'
        #fields=['name','price','details']
        #fields =['name','details']
        
        

class shopForm(forms.ModelForm):
    class Meta:
        model=shop
        fields='__all__'
        

class studentForm(forms.ModelForm):
    class Meta:
        model=student
        fields='__all__'
        
class profileForm(forms.ModelForm):
    class Meta:
        model=profile
        exclude=['us']
        # fields='__all__'
        
class commentForm(forms.ModelForm):
    class Meta:
        model=Comment
        fields=['cmnt']
        
        