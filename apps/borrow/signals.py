from django.db.models.signals import pre_save
from django.dispatch import receiver
from .models import BorrowRequest


@receiver(pre_save, sender=BorrowRequest)
def update_book_copies(sender, instance, **kwargs):
    
    if not instance.pk:
        return 

    old_request = BorrowRequest.objects.get(pk=instance.pk)
    old_status = old_request.status
    new_status = instance.status

    if old_status != "APPROVED" and new_status == "APPROVED":
        if instance.book.available_copies > 0:
            instance.book.available_copies -= 1
            instance.book.save()

    if old_status != "RETURNED" and new_status == "RETURNED":
        instance.book.available_copies += 1
        instance.book.save()
