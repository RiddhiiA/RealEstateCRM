from django.db import models
from users.models import User
from properties.models import Property


class Wishlist(models.Model):
    customer = models.ForeignKey(User,on_delete=models.CASCADE)

    property = models.ForeignKey(Property,on_delete=models.CASCADE)

    added_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer.username} - {self.property.title}"