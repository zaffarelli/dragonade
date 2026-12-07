import os

from django.db import models
from django.contrib import admin
from django.template.loader import get_template
from django.utils.html import html_safe

from xhtml2pdf import pisa
import io
from main.mixins.chiaroscuro_mixin import ChiaroscuroMixin
from main.models.incantessimi import IncantessimoRoll
from main.models.oggetti import Oggetto
from main.utils.mechanics import as_rid, roll
import json
from django.conf import settings
from main.models.scales import Scale




class ArtefattoCategory(models.IntegerChoices):
    WEAPON = 0, "Arme"
    ARMOR = 1, "Armure"
    CONSUMABLE = 2, "Consomable"
    TOME = 3, "Tôme"
    MISCELLANEOUS = 666, "Divers"

class ArtefattoPeriod(models.IntegerChoices):
    ONCE = 0, "Unique"
    PER_TURN = 1, "Par Tour"
    PER_HD = 2, "Par HD"
    PER_DAY = 3, "Par Jour"

class Artefatto(models.Model,ChiaroscuroMixin):
    class Meta:
        ordering = ['name']
        verbose_name = "Artefatto"
        verbose_name_plural = "Artefatti"

    name = models.CharField(default="", max_length=256)
    rid = models.CharField(default="xxx", max_length=256, blank=True)
    equipment_match = models.CharField(default="xxx", max_length=256, blank=True)
    equipment_code = models.CharField(default="", max_length=256, blank=True)
    category = models.PositiveIntegerField(default=ArtefattoCategory.MISCELLANEOUS, choices=ArtefattoCategory.choices,
                                           blank=True)
    roll = models.IntegerField(default=IncantessimoRoll.NONE, choices=IncantessimoRoll.choices, blank=True)
    owner = models.CharField(default="", max_length=256, blank=True)
    creator = models.CharField(default="", max_length=256, blank=True)
    glance = models.CharField(default="", max_length=256, blank=True)
    materials = models.CharField(default="", max_length=256, blank=True)
    description = models.TextField(default="", max_length=1024, blank=True)
    rules = models.TextField(default="", max_length=2048, blank=True)
    notes = models.TextField(default="", max_length=1024, blank=True)
    mastery = models.PositiveIntegerField(default=0, blank=True)
    inertia = models.IntegerField(default=0, blank=True)
    period = models.PositiveIntegerField(default=ArtefattoPeriod.ONCE, choices=ArtefattoPeriod.choices, blank=True)
    gems_str = models.CharField(default="", max_length=512, blank=True)
    scales_str = models.CharField(default="", max_length=512, blank=True)
    pdr = models.IntegerField(default=1, blank=True)
    charges = models.IntegerField(default=0, blank=True)

    mod_ini = models.IntegerField(default=0, blank=True)
    mod_man = models.IntegerField(default=0, blank=True)
    mod_dmg = models.IntegerField(default=0, blank=True)

    price = models.PositiveIntegerField(default=1000, blank=True)
    power = models.IntegerField(default=0, blank=True)
    sogni = models.CharField(max_length=256, default="DEF", blank=True)

    features = models.TextField(default="", max_length=2048, blank=True)
    # data = {}

    def __str__(self):
        return f"{self.name} [{self.category}]"

    def fix(self):
        self.chiaroscuro()
        self.rid = as_rid(f"{self.name}")
        self.solve_features()
        self.calculate_power()

        if self.equipment_match != "xxx":
            Oggetto.objects.filter(rid=self.rid).delete()
            found = Oggetto.objects.filter(name=self.equipment_match)
            if len(found)==1:
                o = found.first()
                self.equipment_code = o.rid
                o.pk = None
                o.name = self.name
                o.special = True
                o.price = self.price
                o.mod_ini = self.mod_ini
                o.mod_att = self.mod_man
                o.mod_dom = self.mod_dmg
                o.save()

        # self.power = round(self.power / 5)
        self.price = self.power * 100

    def co_push(self):
        """
            The Chiaroscuro push function adds more fields to the data structure prepared,
            like additional interpretation of values or alternative names.
        """
        self._data['category_str'] = self.get_category_display()
        self._data['period_str'] = self.get_period_display()
        self._data['all_gems'] = self.all_gems
        self._data['roll'] = self.get_roll_display()


    def solve_features(self):
        if len(self.features)>0:
            from main.models.gems import Gem
            new_features = []
            features = self.features.split("§")
            for feature in features:
                words = feature.split(";")
                if len(words)>0:
                    power = words[0]
                    size = int(words[1])
                    scale_type = words[2]
                    attached_to_scale = words[3]
                if len(attached_to_scale)==0:
                    # Create scale
                    scale = Scale()
                    scale.type = Scale.take(scale_type)
                    scale.effect = power
                    scale.size = size
                    scale.save()
                    support_gem = Gem.take(scale,self)
                    scale.gem = support_gem.code
                    scale.save()
                    support_gem.scale_type = scale.type
                    support_gem.save()
                    attached_to_scale = scale.code
                new_features.append(f"{power};{size};{scale_type};{attached_to_scale}")

            self.features = "§".join(new_features)

    @property
    def features_str(self):
        sentences = []
        if len(self.features) > 0:
            features = self.features.split("§")
            for feature in features:
                words = feature.split(";")
                sentences.append(f"[{words[0]} S:{words[1]} T:{words[2]} G:{words[3]}]")
        return "\n".join(sentences)

    def calculate_power(self):
        self.power = self.mastery + self.pdr * 3 + self.mod_ini*2 + self.mod_man*2 + self.mod_dmg*3
        if len(self.features) > 0:
            features = self.features.split("§")
            for feature in features:
                words = feature.split(";")
                print(f"Found feature: {feature}")
                if len(words[3])>0:
                    from main.models.gems import Gem
                    scales = Scale.objects.filter(code=words[3])
                    if len(scales)>0:
                        scale = scales.first()
                        print(f"Found scale: {scale}")
                        self.power += scale.power




    def clear_features(self):
        if len(self.features)>0:
            gem_codes = []
            scale_codes = []
            for gem in self.gems:
                gem_codes.append(gem.code)
                for scale in gem.scales:
                    scale_codes.append(scale.code)
            from main.models.scales import Scale
            Scale.objects.filter(code__in=scale_codes).delete()
            from main.models.gems import Gem
            Gem.objects.filter(code__in=gem_codes).delete()
            sentences = []
            features = self.features.split("§")
            for feature in features:
                words = feature.split(";")
                sentences.append(f"{words[0]};{words[1]};{words[2]};")
            self.features = "§".join(sentences)
            self.save()




    @property
    def get_equipment(self):
        str = "---"
        if (self.equipment_match) != "xxx":
            str = self.equipment_match
        return str

    @property
    def gems(self):
        from main.models.gems import Gem
        my_gems = Gem.objects.filter(artefatto=self.rid)
        return my_gems

    @property
    def all_gems(self):
        all = []
        for gem in self.gems:
           all.append(gem.export_to_json())
        return all

    def export_to_json(self):
        self.model_to_data()
        return self._data

    def applyValuePush(self, att, val):
        if type(getattr(self, att)) == int:
            setattr(self, att, int(val))
        else:
            setattr(self, att, val)
        self.save()
        return True

    def value_shift(self,param,back):
        current_value = getattr(self, param)
        dataset = self.identify_value_by_name(param)
        if dataset is None:
            if param == "category":
                dataset = ArtefattoCategory.values
            elif param == "period":
                dataset = ArtefattoPeriod.values
            elif param == "roll":
                dataset = IncantessimoRoll.values
            else:
                print(f"Unknown param {param} for {self.type}")
        next_value_index = 0
        for k, v in enumerate(dataset):
            if v == current_value:
                next_value_index = (k + back) % len(dataset)
        setattr(self, param, dataset[next_value_index])
        self.save()


    @classmethod
    def spawn(cls):
        item = cls()
        item.name = f"Nouveau ({roll(faces=12)}-{roll(faces=12)}-{roll(faces=12)})"
        item.save()
        return item.id

    @classmethod
    def references(cls):
        json_list = []
        for item in cls.objects.order_by("name"):
            json_list.append({"name": item.name, "rid": item.rid})
        return json_list

    @classmethod
    def export_to_pdf(cls):
        import datetime
        context = {"full_name": "Artefacts Draconiques", "release_date": datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        context["type"] = "artefatto"
        context["categories"] = {}

        for k, v in ArtefattoCategory.choices:
            if k > 1:
                context["categories"][v] = [i.export_to_json() for i in cls.objects.filter(category=k).order_by("name")]

        template = get_template('main/PDF/extract.html')
        html = template.render(context)
        filename = os.path.join(settings.MEDIA_ROOT, 'pdf/extracts/artefatti.pdf')
        es_pdf = open(filename, 'wb')
        pdf = pisa.pisaDocument(io.BytesIO(html.encode('utf-8')), es_pdf)
        if not pdf.err:
            es_pdf.close()
        else:
            print(pdf.err)



class ArtefattoAdmin(admin.ModelAdmin):
    from main.utils.mechanics import refix, unfeature
    ordering = ['name']
    list_display = ["name", "features_str", "category", "power"]
    list_filter = ['category',"sogni"]
    search_fields = ['name', "description"]
    list_editable = []
    actions = [refix, unfeature]
