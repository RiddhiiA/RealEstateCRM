from django.shortcuts import redirect, get_object_or_404,render
from .models import Wishlist
from properties.models import Property
from django.contrib.auth.decorators import login_required


@login_required
def add_to_wishlist(request, property_id):

    property = get_object_or_404(
        Property,
        id=property_id
    )
    
    Wishlist.objects.get_or_create(
    customer=request.user,
    property=property
)

    return redirect('property_list')


def my_wishlist(request):

    wishlist_items = Wishlist.objects.filter(
        customer=request.user
    )

    return render(
        request,
        'my_wishlist.html',
        {
            'wishlist_items': wishlist_items
        }
    )
    

@login_required
def remove_from_wishlist(request, property_id):

    wishlist_item = get_object_or_404(
        Wishlist,
        customer=request.user,
        property_id=property_id
    )

    wishlist_item.delete()

    return redirect('my_wishlist')