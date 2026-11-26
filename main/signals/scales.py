from django.db.models.signals import pre_save
from django.dispatch import receiver
from main.models.scales import Scale


@receiver(pre_save, sender=Scale, dispatch_uid='pre_save_scale')
def pre_save_scale(sender, instance, **kwargs):
    instance.fix()
