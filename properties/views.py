from django.shortcuts import render,redirect
from .forms import AddnewProperty
from .models import Property
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login,logout
from django.shortcuts import get_object_or_404


#only admin can access this page
def AddNewproperty_view(request):
    if request.method == 'POST':
        form = AddnewProperty(
            request.POST,
            request.FILES
        )
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = AddnewProperty()
    return render(
        request,
        'addnewproperty.html',
        {'form': form}
    )
    
def property_list(request):
   #select * from properties_property model-table
    properties = Property.objects.all()

    return render(
        request,
        'property_list.html',
        {'properties': properties}
    ) 
    
def edit_property(request, id):
    property = get_object_or_404(
        Property,
        id=id
    )

    if request.method == 'POST':
        form = AddnewProperty(
            request.POST,
            request.FILES,
            instance=property
        )
        if form.is_valid():
            form.save()
            return redirect('/properties/')
    else:
        form = AddnewProperty(
            instance=property
        )
    return render(
        request,
        'edit-property.html',
        {'form': form}
    )
    
def property_detail(request, id):
    property = get_object_or_404(
        Property,
        id=id
    )

    return render(
        request,
        'property_detail.html',
        {
            'property': property
        }
    )    


def delete_property(request, id):
    property = get_object_or_404(
        Property,
        id=id
    )

    property.delete()

    return redirect('/properties/')