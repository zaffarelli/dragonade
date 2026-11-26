from django.db.models.signals import pre_save
from django.dispatch import receiver
from main.models.gems import Gem


@receiver(pre_save, sender=Gem, dispatch_uid='pre_save_gem')
def pre_save_gem(sender, instance, **kwargs):
    instance.fix()

