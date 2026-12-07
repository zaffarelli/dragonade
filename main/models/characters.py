from multiprocessing.util import abstract_sockets_supported

from django.db import models
from main.mixins.chiaroscuro_mixin import ChiaroscuroMixin
from main.models.oggetti import OggettoCategory
from main.utils.ref_dragonade import DRAGONADE_CHARACTER_STATISTICS, SHORTCUTS, stress_cost
from main.utils.mechanics import as_rid, Nougardine, roll, Severity, Chaser
from datetime import datetime
import math
import json


class Character(models.Model, ChiaroscuroMixin):
    class Meta:
        abstract = True

    name = models.CharField(max_length=256)
    rid = models.CharField(max_length=256, default="", blank=True)
    randomize = models.BooleanField(default=False, blank=True)
    title = models.CharField(max_length=256, default="", blank=True)
    aka = models.CharField(max_length=256, default="", blank=True)
    figure = models.CharField(max_length=256, default="", blank=True)
    group = models.CharField(max_length=256, default="", blank=True)
    team = models.CharField(max_length=256, default="", blank=True)
    factions = models.CharField(max_length=256, default="", blank=True)
    entrance = models.TextField(max_length=1024, default="", blank=True)
    birthhour = models.IntegerField(default=0, blank=True)
    is_selected = models.BooleanField(default=False, blank=True)
    is_female = models.BooleanField(default=False, blank=True)
    is_lefty = models.BooleanField(default=False, blank=True)
    is_new = models.BooleanField(default=True, blank=True)
    skills_creation_ok = models.BooleanField(default=False, blank=True)
    attributes_creation_ok = models.BooleanField(default=False, blank=True)
    is_battle_ready = models.BooleanField(default=False, blank=True)
    age = models.PositiveIntegerField(default=20, blank=True)
    height = models.PositiveIntegerField(default=150, blank=True)
    weight = models.PositiveIntegerField(default=0, blank=True)
    SON = models.IntegerField(default=0, blank=True)
    FAB = models.IntegerField(default=0, blank=True)
    REV = models.IntegerField(default=0, blank=True)
    IMP = models.IntegerField(default=0, blank=True)
    ENC = models.FloatField(default=0.0, blank=True)
    SUS = models.IntegerField(default=0, blank=True)
    RES = models.IntegerField(default=0, blank=True)
    FAT = models.IntegerField(default=0, blank=True)
    VIE = models.IntegerField(default=0, blank=True)

    COM = models.IntegerField(default=0, blank=True)
    EFF = models.IntegerField(default=0, blank=True)
    PAS = models.IntegerField(default=0, blank=True)
    RAI = models.IntegerField(default=0, blank=True)

    prot = models.IntegerField(default=0, blank=True)
    color = models.CharField(max_length=9, default="#808080", blank=True)
    team_color = models.CharField(max_length=10, default="", blank=True)
    gamers_team = models.BooleanField(default=False, blank=True)
    gear = models.TextField(max_length=1024, default="", blank=True)
    spells = models.TextField(max_length=1024, default="", blank=True)
    poteri_speciali = models.TextField(max_length=1024, default="", blank=True)
    artefatti = models.TextField(max_length=1024, default="", blank=True)
    bug_list = models.TextField(default="", max_length=1024, blank=True)
    imc = models.FloatField(default=0, blank=True)
    imc_boost = models.FloatField(default=0, blank=True)
    place = models.CharField(max_length=256, default="", blank=True)
    attributes = models.CharField(max_length=64, default="", blank=True)
    secondaries = models.CharField(max_length=64, default="", blank=True)
    skills_weapons = models.CharField(max_length=128, default="", blank=True)
    skills_generic = models.CharField(max_length=128, default="", blank=True)
    skills_peculiar = models.CharField(max_length=128, default="", blank=True)
    skills_specialized = models.CharField(max_length=128, default="", blank=True)
    skills_knowledge = models.CharField(max_length=128, default="", blank=True)
    skills_draconic = models.CharField(max_length=128, default="", blank=True)
    indice = models.IntegerField(default=0, blank=True)
    indice_attributes = models.IntegerField(default=0, blank=True)
    indice_skills = models.IntegerField(default=0, blank=True)
    tai_guideline = models.CharField(max_length=128, default="", blank=True)
    total_attributes = models.IntegerField(default=0, blank=True)
    total_skills = models.IntegerField(default=0, blank=True)
    priority = models.IntegerField(default=0, blank=True)
    klass = models.CharField(max_length=16, default="Character", blank=True)
    protection_map = models.CharField(max_length=256, blank=True, default="H-0-X C-0-X A-0-X B-0-X L-0-X M-0-X")
    skills_map_str = models.TextField(max_length=2048 * 6, default="{}", blank=True)
    archetype_str = models.TextField(max_length=2048 * 2, default="{}", blank=True)
    old_creation_attributes = models.BooleanField(default=False, blank=True)
    pure_skills_total = models.CharField(default="", max_length=32, blank=True)
    sogni = models.CharField(max_length=256, default="DEF", blank=True)
    travel_points = models.IntegerField(default=0, blank=True)
    stress_acquired = models.IntegerField(default=0, blank=True)
    stress_used = models.IntegerField(default=0, blank=True)
    stress_remaining = models.IntegerField(default=0, blank=True)
    malus_AGI = models.IntegerField(default=0, blank=True)
    malus_DEX = models.IntegerField(default=0, blank=True)
    malus_VUE = models.IntegerField(default=0, blank=True)
    malus_OUI = models.IntegerField(default=0, blank=True)
    description = models.TextField(max_length=4096, default="", blank=True)
    power = models.IntegerField(default=0, blank=True)

    bugs = []

    def __str__(self):
        return f"p_{self.id}"

    def make_rid(self):
        if len(self.rid) == 0:
            self.rid = as_rid(self.name)
            self.rid = self.type[:3].upper() + "_" + self.rid

    def applyIncDec(self, att, chg):
        # self.export_to_json()
        result = False
        offset = 0
        if chg == 'plus':
            offset = 1
        elif chg == 'minus':
            offset = -1
        print("applyIncDec")
        if offset:
            val = self.value_for(att)
            # print(f"{val} type:{type(val).__name__}")
            if type(val).__name__ == "str":
                val = int(val)
            val += offset
            result = self.overwrite_for(att, val)
            print(f"Result = {att} => {val} = {result}")
            if result:
                # self.updateFromStruct()
                self.save()
        return result

    def applyValuePush(self, att, val):
        result = self.overwrite_for(att, val)
        if result:
            self.save()
        return result

    def has_bug(self):
        return len(self.bugs) > 0

    has_bug.boolean = True

    def fix(self):
        self.bugs = []
        self.chiaroscuro()
        # initializers
        if len(self.pure_skills_total) == 0:
            self.pure_skills_total = "0 0 0 0 0 0"
        if len(self.protection_map) == 0:
            self.protection_map = "H-0-X C-0-X AS-0-X AW-0-X LS-0-X LW-0-X"
        if self.birthhour == 0:
            self.birthhour = roll(faces=12, explodes=False)
        self.initialize()
        self.make_rid()
        secondaries = [0, 0, 0, 0]
        for k in DRAGONADE_CHARACTER_STATISTICS['SECONDARIES']['LIST']:
            if "FORMULA" in k:
                val = self.from_formula(k['PARAMS'], k['FORMULA'])
                secondaries[k['ORDER']] = str(val)
        self.secondaries = " ".join(secondaries)
        for k in DRAGONADE_CHARACTER_STATISTICS['MISC']['LIST']:
            if "FORMULA" in k:
                val = self.from_formula(k['PARAMS'], k['FORMULA'])
                setattr(self, k["NAME"], val)
        # self.tai_guideline = tai_guidelines(self.value_for('TAI'))
        self.compute_weight()

        #
        # if self.height > 0:
        #     self.imc = math.floor(self.weight / ((self.height / 100) ** 2) * 10) / 10
        self.fix_protection_map()
        self.calc_indice()
        self.challenge_equipment()
        self.challenge_skills()
        self.bug_list = "§".join(self.bugs)
        # print(self.bug_list)
        # self.export_to_json()

    def compute_weight(self):
        """
            IMC = 15 -> 35
            IMC = 10 + 2 * TAI + 1xCON + 1xFOR
        """
        h = int(self.height)
        if h <= 0:
            h = 170
        height = h / 100
        IMC = 15 + int(self.value_for("CON")) * 0.5 + int(self.value_for("FOR")) - int(self.value_for("AGI")) * 1 + int(self.value_for("AGI")) + (
                5 - int(self.value_for("APP")))
        weight = (IMC + float(self.imc_boost)) * height ** 2
        self.imc = IMC
        self.weight = round(weight)

    def initialize(self):
        """
            Initialize model properties:
            - attributes to 1
            - secondaries to 1
            - skills_x properties with default values according to reference.
            And do all of this according to the reference.
        """
        from main.utils.ref_dragonade import DRAGONADE_CHARACTER_STATISTICS
        if len(self.attributes) == 0:
            list = ["1" for _ in DRAGONADE_CHARACTER_STATISTICS['ATTRIBUTES']['LIST']]
            self.attributes = " ".join(list)
        if len(self.secondaries) == 0:
            list = ["1" for _ in DRAGONADE_CHARACTER_STATISTICS['SECONDARIES']['LIST']]
            self.secondaries = " ".join(list)
        for k, cat in DRAGONADE_CHARACTER_STATISTICS['SKILLS'].items():
            list = [f"{cat['DEFAULT']}" for _ in cat['LIST']]
            tgt_property = f"skills_{k.lower()}"
            if len(getattr(self, tgt_property)) == 0:
                setattr(self, tgt_property, " ".join(list))

    def calculate_team(self):
        import hashlib
        gfg = hashlib.blake2s(digest_size=2)
        gfg.update(bytes(self.team, 'UTF-8'))
        x = gfg.digest()
        self.team_color = x.decode('UTF-8')
        return self.team_color

    @classmethod
    def stress_map(cls):
        xspan = [-10, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
        yspan = [-5, -4, -3, -2, -1, 0]
        for x in xspan:
            if x == -10:
                print(f"{'--------------------- Table de Stress ---------------------':>59}")
                print(f"  V à V+1 ", end="\t")
            else:
                print(f"{x:3} à {x + 1:3} ", end="\t")
            for y in yspan:
                if x >= y:
                    i = stress_cost(x, x + 1, y)
                    print(f"{i:3}", end="\t")
                if x == -10:
                    print(f"{y:3}", end="\t")
            print("")
        print("(Les attributs sont considérés à -5)")

    def expected_totals(self):
        attr_total, skill_total = 0, 0
        if self.__class__.__name__ == "Viaggiatore":
            attr_total, skill_total = 126, 145
        elif self.__class__.__name__ == "Nativo":
            attr_total, skill_total = 114, 50
        elif self.__class__.__name__ == "Creatura":
            attr_total, skill_total = 0, 0
        return attr_total, skill_total

    def calc_indice(self):
        self.total_attributes = 0
        self.power = 0
        for a in self.attributes.split(" "):
            self.total_attributes += int(a) + 5
            self.power += int(a)
        self.total_skills = 0
        default = 0
        nondefault_cnt = 0
        try:
            for kc, vc in DRAGONADE_CHARACTER_STATISTICS['SKILLS'].items():
                for ks in vc['LIST']:
                    v = int(self.value_for(ks['NAME']))
                    base = vc['DEFAULT']
                    default += base
                    if v != base:
                        nondefault_cnt += 1
                        self.total_skills += v - base
                        self.power += v
        except:
            pass
        self.REV = int(self.SON) + int(self.FAB)
        a, s = self.expected_totals()
        self.total_attributes -= a
        self.total_skills -= s
        self.power = self.total_attributes*3 + self.total_skills + int(self.SON)*5
        self.power += self.incantessimi_power()
        self.power += self.artefatti_power()
        self.power += self.poteri_speciali_power()

    def incantessimi_power(self):
        total = 0
        if len(self.spells)>0:
            from main.models.incantessimi import Incantessimo
            incantessimi = Incantessimo.objects.filter(rid__in=self.spells.split(" "))
            for incantessimo in incantessimi:
                total += incantessimo.power
            print(f"Incantessimi total power for {self.name} is {total}.")
        return round(total/10)

    def artefatti_power(self):
        total = 0
        return total


    def poteri_speciali_power(self):
        total = 0
        return total

    def ref_to_struct(self, src_ref):
        """        
            self.attributes -> self._data['attributes'], self.skills_generic -> self._data['skills']['generic']
            :param src_ref: source reference among the user filled properties o f the instance
            :returns: nothing / works directly on the instance
        """
        debug = self.name.startswith("Estelle")
        j = json.loads(self.skills_map_str)

        if "all" in j:
            cvs = j["all"]
        else:
            cvs = {}
        if len(src_ref) > 0:
            transversal = src_ref.split('_')
            src_struct = DRAGONADE_CHARACTER_STATISTICS
            for p in transversal:
                src_struct = src_struct[p]
            tlow = transversal[0].lower()
            branch = tlow[:4]
            if len(transversal) == 1:
                if tlow == "attributes":
                    cnt = 0
                    arr = getattr(self, tlow).split(' ')
                    for item in src_struct['LIST']:

                        val = int(arr[cnt])
                        self._data[branch][item['NAME']] = val if cnt < len(arr) else src_struct['DEFAULT']
                        if self.type == "Nativo":
                            if val != 4:
                                if debug:
                                    print(f"{self.name} {self.type} {item['NAME']} {val}")
                                self._data['quick_attr'][item['NAME']] = val
                        cnt += 1
                elif tlow == "secondaries":
                    cnt = 0
                    arr = getattr(self, tlow).split(' ')
                    for item in src_struct['LIST']:
                        self._data[branch][item['NAME']] = int(arr[cnt]) if cnt < len(arr) else src_struct['DEFAULT']
                        cnt += 1
            elif len(transversal) == 2:
                if tlow == "skills":
                    cnt = 0
                    self._data[branch][transversal[1].lower()] = {}
                    arr = getattr(self, src_ref.lower()).split(' ')
                    for item in src_struct['LIST']:

                        self._data[branch][transversal[1].lower()][item['NAME']] = {"val": 666, "abs": 666, "cv": ""}
                        self._data[branch][transversal[1].lower()][item['NAME']]['val'] = int(arr[cnt]) if cnt < len(arr) else src_struct['DEFAULT']
                        self._data[branch][transversal[1].lower()][item['NAME']]['abs'] = self._data[branch][transversal[1].lower()][item['NAME']]['val'] - \
                                                                                          src_struct['DEFAULT']
                        if item['NAME'] in cvs:
                            self._data[branch][transversal[1].lower()][item['NAME']]['cv'] = cvs[item['NAME']]
                        cnt += 1
            else:
                print(f"!!! Error: Don't know what to do with [{src_ref}]...")

    def skills_summary(self, full=False):
        """
            Select only skills with a non default value.
            :returns: JSON list of the skills with a non default value.
        """
        SKILLS = DRAGONADE_CHARACTER_STATISTICS["SKILLS"]

        if full:
            count_vals = [0 for _ in range(20)]
            count_postes = [0 for _ in range(6)]
            skill_sets = ["weapons", "generic", "peculiar", "specialized", "knowledge", "draconic"]
            all = {"weapons": [], "generic": [], "peculiar": [], "specialized": [], "knowledge": [], "draconic": []}
            for skill_set in skill_sets:
                REF = SKILLS[skill_set.upper()]
                data = getattr(self, "skills_" + skill_set)
                default = REF["DEFAULT"]
                arrtemp = data.split(" ")
                arr = [int(x) for x in arrtemp]
                if len(arr) == len(REF["LIST"]):
                    for item in REF["LIST"]:
                        if "ORDER" in item:
                            pos = item["ORDER"]
                            v = arr[pos]
                            if v > default:
                                all[skill_set].append({"value": v, "category": REF['NAME'][:1], "default": default, "abs": v - default, "text": item["TEXT"]})
                else:
                    self.bugs.append(f"{self.rid} doesn't have the correct property for [{skill_set}].")
            sorted_all = all
        else:
            all = []
            count_vals = [0 for _ in range(20)]
            count_postes = [0 for _ in range(6)]
            skill_sets = ["weapons", "generic", "peculiar", "specialized", "knowledge", "draconic"]
            for skill_set in skill_sets:
                REF = SKILLS[skill_set.upper()]
                data = getattr(self, "skills_" + skill_set)

                default = REF["DEFAULT"]
                arrtemp = data.split(" ")
                arr = [int(x) for x in arrtemp]
                # print(skill_set,arr)
                if len(arr) == len(REF["LIST"]):
                    for item in REF["LIST"]:
                        if "ORDER" in item:
                            pos = item["ORDER"]
                            v = arr[pos]
                            if v > default:
                                count_postes[default * (-1)] += 1
                                count_vals[v] += 1
                                all.append({"value": v, "category": REF['NAME'][:1], "default": default, "abs": v - default, "text": item["TEXT"]})
                else:
                    self.bugs.append(f"{self.rid} doesn't have the correct property for [{skill_set}].")
            sorted_all = sorted(all, key=lambda k: k['value'], reverse=True)
        return sorted_all

    def export_to_json(self):
        """
            :returns: JSON structure for the instance.
        """
        self.model_to_data()
        return self._data

    def co_push(self):
        """
            Push the contextual data to the self._data structure.
            Most of the job is done through the chiaroscuro mixin, here we only add convenience entries or business centerd entries.
            Be careful not too associate add ons to existing properties of the object.
            :returns: The updated self._data structure
        """
        self._data["attr"] = {}
        self._data["seco"] = {}
        self._data["skil"] = {}
        self._data["deri"] = {}
        self._data['quick_attr'] = {"ALL": 4}
        self.ref_to_struct('ATTRIBUTES')
        self.ref_to_struct('SECONDARIES')
        self.ref_to_struct('SKILLS_WEAPONS')
        self.ref_to_struct('SKILLS_GENERIC')
        self.ref_to_struct('SKILLS_PECULIAR')
        self.ref_to_struct('SKILLS_SPECIALIZED')
        self.ref_to_struct('SKILLS_KNOWLEDGE')
        self.ref_to_struct('SKILLS_DRACONIC')
        self._data['fatigue_points'], self._data['fatigue_map'] = self.computeFatigue(self.FAT)
        self._data['has_bug'] = self.has_bug()
        self._data['spells_details'] = self.collect_spells()
        self._data['artefatti_details'] = self.collect_artefacts()
        self._data['poteri_details'] = self.collect_poteri()

        self._data['shortcuts'] = self.shortcuts()
        self._data['weapons'] = self.gear_to_weapons()
        self._data['other'] = self.gear_to_other()
        self._data['armors'] = self.gear_to_armors()
        self._data["skills_summary"] = self.skills_summary()
        self._data["skills_full"] = self.skills_summary(full=True)
        self._data['roster_text'] = self.roster_as_text()

        if self.type == "Viaggiatore":
            t = self.pure_skills_total.split(" ")
            tt = [int(x) for x in t]
            self._data['pure_total_weapons'] = tt[0]
            self._data['pure_total_generic'] = tt[1]
            self._data['pure_total_peculiar'] = tt[2]
            self._data['pure_total_specialized'] = tt[3]
            self._data['pure_total_knowledge'] = tt[4]
            self._data['pure_total_draconic'] = tt[5]

        now = datetime.now().strftime("%Y/%m/%d, %H:%M:%S")
        self._data['last_update'] = now
        self._data['bug_list'] = self.bug_list

    def spells_analysis(self):
        spells = self.collect_spells()
        total = 0
        for spell in spells:
            total += spell["power"]
        return total

    def computeFatigue(self, x):
        i = x
        pf_total = 0
        str = ""
        k = 0
        while i > 0:
            pf = 2 + math.ceil(i / 2)
            for z in range(pf):
                str += f"o "
                k += 1
            str += "__nl__"
            i -= 1
            pf_total += pf
        return pf_total, str

    def gear_to_weapons(self):
        # print("******* GEAR TO WEAPONS *******")
        """
            Grab elements from the gear stack list that are neither weapons.
            :returns: JSON list of the elements fetched.
        """
        from main.models.oggetti import Oggetto
        list = []
        # print(self.gear.split(" "))
        weapons = Oggetto.objects.filter(category__in=[OggettoCategory.MEL, OggettoCategory.TIR, OggettoCategory.LAN], rid__in=self.gear.split(" ")).order_by(
            "category")
        # print(len(weapons))
        for weapon in weapons:
            # print(weapon)
            svs = {"18": "MEL", "19": "TIR", "20": "LAN"}
            stat_value = self.value_for(svs[str(weapon.category)])
            related_skills = weapon.related_skill.split(" ")
            d = weapon.export_to_json()
            worst = 1000
            for related_skill in related_skills:
                val = self.value_for(related_skill)
                if int(val) < worst:
                    worst = int(val)
                    d['related_skill_value'] = int(val)
                    e, _ = self.entry_for(related_skill)
                    if e:
                        d['related_skill_text'] = e["TEXT"]
            # Data specific to the character applied to the wepon's data
            d['stat_value'] = stat_value
            d['stat_name'] = svs[str(weapon.category)]
            d['IMP'] = self.IMP
            d['base_score'] = int(stat_value) + int(d['related_skill_value']) + int(d["mod_att"]) + int(d['maneuver'])
            d['stat_skill'] = f"{svs[str(weapon.category)]}+{d['related_skill_value']}+Man={int(stat_value) + int(d['related_skill_value'])}"
            list.append(d)
            # print(d)
        return list

    def gear_to_other(self):
        """
            Grab elements from the gear stack list and get all of those that are neither armor or weapon.
            :returns: JSON list of the elements fetched.
        """
        from main.models.oggetti import Oggetto
        list = []
        others = Oggetto.objects.exclude(category__in=[OggettoCategory.MEL, OggettoCategory.TIR, OggettoCategory.LAN]).filter(
            rid__in=self.gear.split(" ")).order_by("category")
        for other in others:
            o = other.export_to_json()
            list.append(o)
        return list

    def gear_to_armors(self):
        from main.models.oggetti import Oggetto
        list = []
        pmap = {}
        words = self.protection_map.split(" ")
        for word in words:
            if len(word) > 0:
                pieces = word.split("-")
                pmap[pieces[0]] = {"protection": pieces[1], "source": pieces[2]}
        armors = Oggetto.objects.filter(prot__gte=1, rid__in=self.gear.split(" ")).order_by("materiaux")
        for armor in armors:
            x = armor.prot
            a = armor.export_to_json()
            a["numeric_cover"] = ""
            parts = armor.cover.split(" ")
            for part in parts:
                # print(a["numeric_cover"])
                if part == "-":
                    a["numeric_cover"] += f"0 "
                else:
                    a["numeric_cover"] += f"{x} "
            a["numeric_cover"].strip()
            list.append(a)
        return list

    def collect_spells(self):
        from main.models.incantessimi import Incantessimo
        list = []
        if len(self.spells) > 0:
            arr = self.spells.split(" ")
            incantessimi = Incantessimo.objects.filter(rid__in=arr).order_by("category")
            for incantessimo in incantessimi:
                list.append(incantessimo.export_to_json())
        # else:
        #     print("No Spells")
        sorted_all = sorted(list, key=lambda k: k['path'], reverse=False)
        return sorted_all

    def collect_artefacts(self):
        from main.models.artefatti import Artefatto
        list = []
        if len(self.artefatti) > 0:
            arr = self.artefatti.split(" ")
            artefatti = Artefatto.objects.filter(rid__in=arr)
            for artefatto in artefatti:
                list.append(artefatto.export_to_json())
        sorted_all = sorted(list, key=lambda k: k['category'], reverse=False)
        return sorted_all


    def collect_poteri(self):
        from main.models.poteri_speciali import PotereSpeciale
        list = []
        if len(self.poteri_speciali) > 0:
            arr = self.poteri_speciali.split(" ")
            poteri = PotereSpeciale.objects.filter(rid__in=arr).order_by("power_type")
            for potero in poteri:
                list.append(potero.export_to_json())
        sorted_all = sorted(list, key=lambda k: k['power_type'], reverse=False)
        return sorted_all


    def shortcuts(self):
        list = []
        # for sc in SHORTCUTS:
        #     attr = int(self.value_for(sc[1]))
        #     skill = int(self.value_for(sc[2]))
        #     # print(sc, attr, skill)
        #     list.append({
        #         "roll": sc[0],
        #         "val": attr + skill
        #     })
        return list

    def from_formula(self, params, formula):
        parameter_values = []
        for p in params.split(" "):
            if len(p) > 0:
                val = int(self.value_for(p))
                parameter_values.append(val)
        return formula(parameter_values)

    def value_for(self, str):
        result = None
        entry, statistic_property = self.entry_for(str)
        if entry:
            # print(f"### Values : {str} => {where}")
            if "ORDER" in entry:
                datalist = getattr(self, statistic_property)
                if type(datalist).__name__ == 'str':
                    parts = datalist.split(" ")
                    x = entry["ORDER"]
                    if x < len(parts):
                        result = parts[x]
                    else:
                        print(f"Data out of bounds for {statistic_property}")
                else:
                    result = datalist[entry["ORDER"]]
                # print(f"### Result = {result}")
            else:
                result = getattr(self, statistic_property)
        return result

    def overwrite_for(self, str, val):
        result = False
        entry, statistic_property = self.entry_for(str)
        print(f"Entry for [{str}] is {statistic_property}: {entry}")
        if entry:
            if "ORDER" in entry:
                print(f"Ordered entry is {entry['ORDER']}")
                datalist = getattr(self, statistic_property)
                print(f"[{datalist}]")
                parts = datalist.split(" ")
                parts[entry["ORDER"]] = f"{val}"
                setattr(self, statistic_property, " ".join(parts))
                print(f"{statistic_property} [{' '.join(parts)}]")
                self.save()
                result = True
            else:
                if type(getattr(self, statistic_property)) == int:
                    setattr(self, statistic_property, int(val))
                else:
                    setattr(self, statistic_property, val)
                self.save()
                result = True
        return result

    def entry_for(self, stat):
        """
            :param stat: the value that entry must match with property NAME
            :returns: the full entry, or {}
        """
        from main.utils.ref_dragonade import DRAGONADE_CHARACTER_STATISTICS
        found = None
        statistic_property = None
        root = DRAGONADE_CHARACTER_STATISTICS
        for bname, branch in root.items():
            if "LIST" in branch:
                for item in branch["LIST"]:
                    if item["NAME"] == stat:
                        if "ORDER" in item:
                            statistic_property = f"{bname.lower()}"
                        else:
                            statistic_property = f"{item['NAME']}"
                        found = item
                        break
            else:
                for sbname, subbranch in branch.items():
                    if "LIST" in subbranch:
                        for item in subbranch["LIST"]:
                            # print(f'Searching... {stat}')
                            if item["NAME"] == stat:
                                # print(f'Found {item["NAME"]} for {stat}')
                                found = item
                                if "ORDER" in item:
                                    statistic_property = f"{bname.lower()}_{sbname.lower()}"
                                else:
                                    statistic_property = f"{item['NAME'].lower()}"
                                break
            if found:
                break

        # result = {}
        # # print(f"ENTRY FOR {str} {stat}")
        # if len(str) > 0:
        #     words = str.upper().split(':')
        #     for word in words:
        #         root = root[word]
        #     if "LIST" in root:
        #         for item in root["LIST"]:
        #             if item["NAME"] == stat.upper():
        #                 result = item
        #                 break
        #     else:
        #         print(f"We might be lost in `entry_for` str=[{str}] stat=[{stat}]: [{root}]")
        return found, statistic_property

    def roster(self):
        """
            Build exportable roster for the character.
            HTML compatible.
        """
        # return "Disabled for now."
        lines = []
        lines.append(f"{self.name}")
        if self.aka != "":
            lines.append(f"{self.aka}")
        if self.entrance != "":
            lines.append(f"{self.entrance}")
        if self.title != "":
            lines.append(f"{self.title}")
        ty = "Créature"
        subty = ""
        if self.type == "Viaggiatore":
            ty = f"({self.player})"
        if self.type == "Nativo":
            ty = "Nativo"
        if self.type == "Creatura":
            subty = (f" ({self.get_creature_type_display()})")
            ty += subty
        lines.append(f"{ty}")

        from main.templatetags.dragonade_filters import as_hour
        if self.type == "Viaggiatore":
            lines.append(f"Destinée: {self.destiny} ({self.travel_points})")
            lines.append(f"Stress: {self.stress_acquired} = {self.stress_used}(U) + {self.stress_remaining}(R)")
        lines.append(f"Heure de Naissance: {as_hour(self.birthhour)}")
        lines.append(f"Taille/Poids: {self.height} cm/{self.weight} kg")
        lines.append(f"Totaux Attributs/Compétences: {self.total_attributes} / {self.total_skills}")
        lines.append("")
        space = "§"
        x = 0
        a = ["", "", "", ""]
        for k, v in self._data["attr"].items():
            a[x % 4] += f"{k} {v!s:{space}>2} "
            x += 1
        x = 0
        for k, v in self._data["seco"].items():
            a[x % 4] += f"| {k} {v!s:{space}>2} "
            x += 1
        x = 0
        m = ["VIE", "FAT", "SUS", "RES"]
        for v in m:
            a[x % 4] += f"| {v} {getattr(self, v)!s:{space}>2} "
            x += 1
        x = 0
        m = ["IMP", "ENC", "FAB", "REV"]
        for v in m:
            a[x % 4] += f"| {v} {getattr(self, v)!s:{space}>2} "
            x += 1
        attributes = f"{a[0]}<br/>{a[1]}<br/>{a[2]}<br/>{a[3]}<br/>"
        lines.append(attributes)

        categories = {
            "M": {"title": "Martiales (-1)", "default": -1, "list": []},
            "G": {"title": "Générales (-1)", "default": -1, "list": []},
            "P": {"title": "Particulières (-2)", "default": -2, "list": []},
            "S": {"title": "Spécialisées (-3)", "default": -3, "list": []},
            "C": {"title": "Connaissances (-4)", "default": -4, "list": []},
            "D": {"title": "Draconiques (-5)", "default": -5, "list": []}
        }
        for v in self._data["skills_summary"]:
            categories[v["category"]]["list"].append(f"{v['text']} [{v['abs']}] {v['value']}")

        skills = ""
        for k, v in categories.items():
            skills += v["title"] + ": "
            skills += ", ".join(v["list"]) + ".<br/>"
        lines.append(skills)

        weapons = f"{'Arme':{space}<20} {'1M':{space}>6} {'2M':{space}>6} {'INI':<3} {'ENG':<3} {'ATT':<3} {'MAN':<3} {'DMG':<3} {'Jet':<14} {'Score':<5}<br/>"
        for w in self._data["weapons"]:
            weapons += f"{w['name']:{space}<20} "
            # print(w)
            if w['category'] == OggettoCategory.MEL:
                if w['plus_dom'] != 0:
                    d1 = f"{w['plus_dom']}+{self.IMP}"
                    weapons += f"{d1:{space}>6} "
                else:
                    weapons += f"{'-':{space}>6} "
                if w['plus_dom_2m'] != 0:
                    d2 = f"{w['plus_dom_2m']}+{math.floor(self.IMP * 2)}"
                    weapons += f"{d2:{space}>6} "
                else:
                    weapons += f"{'-':{space}>6} "
            else:
                weapons += f"{w['plus_dom']:{space}>13} "
            weapons += f"{w['mod_ini']:3} {w['engagement']:3} {w['mod_att']:3} {w['maneuver']:3} {w['mod_dom']:3} {w['stat_skill']:{space}<14} {w['base_score']:5}<br/>"
        lines.append(weapons)

        protection = f"{'':{space}<35} Malus<br/>"
        protection += f'{"Armure/Protection":{space}<35} AGI DEX VUE OUI {"Pr.":3} {"Couverture":<12}<br/>'
        for a in self._data['armors']:
            all_malus = f'{a["malus_AGI"]:3} {a["malus_DEX"]:3} {a["malus_VUE"]:3} {a["malus_OUI"]:3}'
            protection += f"{a['name']:{space}<35} {all_malus} {a['prot']:3} {a['cover']:<12}<br/>"
        protection += f'{"Cumuls Malus":{space}<35} {self.malus_AGI:3} {self.malus_DEX:3} {self.malus_VUE:3} {self.malus_OUI:3}<br/>'
        protection += f"Protection: {self.protection_map}<br/>"

        lines.append(protection)

        lines_VIE = []
        life = ""
        # &#9744;
        for x in range(self.VIE):
            life += "o "
            if x % 5 == 4:
                lines_VIE.append(f"{life}")
                life = ""
        if len(life) > 0:
            lines_VIE.append(f"{life}")

        lines_REV = []
        dream = ""
        # &#9744;
        for x in range(self.REV * 3):
            dream += "o "
            if x % self.REV == self.REV - 1:
                lines_REV.append(f"{dream}")
                dream = ""
        if len(dream) > 0:
            lines_REV.append(f"{dream}")

        _, fatigue = self.computeFatigue(self.FAT)
        # fatigue = fatigue.replace("o","&#9744;")
        lines_FAT = fatigue.split("__nl__")
        txt_v = f"PdV ({self.VIE})"
        txt_f = f"PdF ({self.FAT})"
        txt_r = f"PdR ({self.REV})"
        lines.append(f"{txt_v:<14}{txt_f:<20}{txt_r:<20}")
        for x in range(max(len(lines_VIE), len(lines_FAT), len(lines_REV))):
            s = ""
            nope = 0
            if x < len(lines_VIE):
                s += f"{lines_VIE[x]:<14}"
            else:
                s += f"{'':<14}"
                nope += 1
            if x < len(lines_FAT):
                s += f"{lines_FAT[x]:<20}"
            else:
                s += f"{'':<20}"
                nope += 1
            if x < len(lines_REV):
                s += f"{lines_REV[x]:<20}"
            else:
                s += f"{'':<20}"
                nope += 1
            if nope == 3:
                s = ""
            # print(s)
            s = s.replace("o", "&#9744;")
            lines.append(s)

        return lines

    def pre_sim(self, combat, name="", occurrence=0, color=""):
        from main.models.contestants import Contestant
        all = Contestant.objects.filter(name=name, combat=combat)
        if len(all) == 0:
            a = Contestant()
        else:
            a = all.first()
        a.combat = combat

        a.collect_from_rid(self.rid, self.type, color=color)
        if len(name) > 0:
            a.name = name
        else:
            a.name = a.name + f"___{occurrence}"
        return a

    def roster_as_text(self):
        roster = "<br/>".join(self.roster())
        roster = roster.replace("§", " ").replace("<br/>", "\n").replace("<BR/>", "\n").replace("&#9744;", "¤")
        with open(f"main/rosters/roster_{self.rid}.txt", "w") as f:
            f.write(roster)
        return roster

    @classmethod
    def find_from_rid(cls, rid):
        from main.models.viaggiatori import Viaggiatore
        from main.models.nativi import Nativo
        from main.models.creature import Creatura
        viaggiatori = Viaggiatore.objects.filter(rid=rid)
        nativi = Nativo.objects.filter(rid=rid)
        creature = Creatura.objects.filter(rid=rid)
        item = None
        if len(viaggiatori) == 1:
            item = viaggiatori.first()
        elif len(nativi) == 1:
            item = nativi.first()
        elif len(creature) == 1:
            item = creature.first()
        return item

    def challenge_equipment(self):
        weapons = self.gear_to_weapons()
        for weapon in weapons:
            skills = weapon['related_skill'].split(" ")
            min = 666
            for skill in skills:
                x = int(self.value_for(skill))
                if x < min:
                    min = x
        if min == -1:
            print(f"*** {weapon['related_skill']} {x}")
            self.bugs.append(f"(??) Pas de compétence avec {weapon['name']} ({weapon['related_skill']})§")

    def fix_protection_map(self):
        armors = self.gear_to_armors()
        self.malus_AGI = 0
        self.malus_DEX = 0
        self.malus_VUE = 0
        self.malus_OUI = 0
        map = {}
        self.protection_map = "H-0-X C-0-X A-0-X B-0-X L-0-X M-0-X"
        parts = self.protection_map.split(" ")
        for part in parts:
            x = part.split("-")
            map[x[0]] = {"Part": x[0], "Prot": 0, "Str": x[2]}
        for armor in armors:
            pro = armor["prot"]
            covers = armor["cover"].split(" ")
            for cover in covers:
                if cover in ["H"]:
                    p = "H"
                elif cover in ["C", "T"]:
                    p = "C"
                elif cover in ["AS", "SA", "A"]:
                    p = "A"
                elif cover in ["AW", "WA", "B"]:
                    p = "B"
                elif cover in ["SL", "LS", "L"]:
                    p = "L"
                elif cover in ["WL", "LW", "M"]:
                    p = "M"
                else:
                    p = ""
                if len(p) > 0:
                    map[p]["Prot"] += pro
            self.malus_AGI += armor["malus_AGI"]
            self.malus_DEX += armor["malus_DEX"]
            self.malus_VUE += armor["malus_VUE"]
            self.malus_OUI += armor["malus_OUI"]
        pmap = []
        for k, m in map.items():
            pmap.append(f'{m["Part"]}-{m["Prot"]}-{m["Str"]}')
        self.protection_map = " ".join(pmap)

    def randomize(self):
        pass

    def track_skills_at_creation(self):
        """
            From a root in DRAGONADE_CHARACTER_STATISTICS:
                - Tracks the scores that are greater than expected than the values that should be given at character creation.
                - Tracks if those scores are matching the spots from character creation.
                - This completes the full map of skills affectation at creation.
        """
        # 1) Get all non default characteristics, ordered by absolute
        root = DRAGONADE_CHARACTER_STATISTICS["SKILLS"]
        for x in range(12, 1, -1):
            self.skills_map["values"][f"{x:02}"] = {"perfects": [], "enhanced": [], "low": [], "default": []}
        use_archetype = False
        if self.archetype_str != "{}":
            archetype = json.loads(self.archetype_str)
            use_archetype = True
        self.skills_map["all"] = {}
        levels = self.skills_map["values"]
        # 2) Values
        creation_values = [7, 6, 6, 5, 5, 5, 4, 4, 4, 4, 3, 3, 3, 3, 3, 2, 2, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1]
        # 3) Spots (-5,-4,-3,-2,-1)
        creation_spots = [-5] + [-4 for _ in range(3)] + [-3 for _ in range(6)] + [-2 for _ in range(8)] + [-1 for _ in range(10)]

        # Archetype not yet defined
        if not use_archetype:
            # print("*** NO ARCHETYPE ***")
            # We check only the mapping here
            # for level_key, level in levels.items():
            for level_key in range(20, 0, -1):
                # For each level of the mapping
                for branch_key, branch in root.items():
                    # check all levels in the reference
                    default = branch["DEFAULT"]
                    for stat in branch["LIST"]:
                        tgt = stat["NAME"]
                        val = int(self.value_for(tgt))
                        lvl = level_key
                        absolute = val - default
                        # The pool contains all the values skills already placed
                        if tgt not in self.skills_map["all"]:
                            if val >= 1:
                                if lvl in creation_values:
                                    if default in creation_spots:
                                        if val == lvl:
                                            # Perfect
                                            creation_values.remove(lvl)
                                            creation_spots.remove(default)
                                            self.skills_map["all"][tgt] = {"category": 3, "value": lvl, "rationale": "PERFECT", "code": tgt, "default": default,
                                                                           "stress": 0, "archetype": 1}
        else:
            # Archetype is Ok
            # The mapping has been parsed... just tracking the low ones...
            for branch_key, branch in root.items():
                default = branch["DEFAULT"]
                for stat in branch["LIST"]:
                    tgt = stat["NAME"]
                    val = int(self.value_for(tgt))
                    absolute = val - default
                    # if tgt not in self.skills_map["all"]:
                    if not tgt in archetype:
                        if absolute > 0:
                            self.skills_map["all"][tgt] = {"category": 2, "value": val, "rationale": "LOW", "code": tgt, "default": default, "archetype": 0}
                        else:
                            if use_archetype:
                                if tgt in archetype:
                                    entry = archetype[tgt]
                                    if entry["value"] < val:
                                        self.skills_map["all"][tgt] = {"category": 4, "value": val, "rationale": "ENHANCED", "code": tgt,
                                                                       "default": default, "stress": 0, "archetype": 0}
                    else:
                        if tgt in archetype:
                            entry = archetype[tgt]
                            if entry["value"] < val:
                                creation_values.remove(entry["value"])
                                creation_spots.remove(default)
                                self.skills_map["all"][tgt] = {"category": 4, "value": entry["value"], "rationale": "ENHANCED", "code": tgt,
                                                               "default": default, "stress": 0, "archetype": 1}
                            elif entry["value"] == val:
                                creation_values.remove(entry["value"])
                                creation_spots.remove(default)
                                self.skills_map["all"][tgt] = {"category": 3, "value": entry["value"], "rationale": "PERFECT", "code": tgt,
                                                               "default": default, "stress": 0, "archetype": 1}
                                # else:
                                #     self.skills_map["all"][tgt] = {"category": 1, "value": val, "rationale": "DEFAULT", "code": tgt, "default": default, "archetype": 0}

        self.skills_creation_ok = len(creation_values) + len(creation_spots) == 0
        if self.skills_creation_ok:
            print("*** READY FOR ARCHETYPE ***")
        # else:
        # print("*** ARCHETYPE UNDEFINED ***")
        self.skills_map["values"] = levels

    def challenge_skills(self):
        """
            Checks for the amount of by default skills against skills enhanced with stress
        """
        if self.type != "Viaggiatore":
            pass
        else:
            self.skills_map = {
                "name": self.name,
                "all": {},
                "values": {}
            }
            self.track_skills_at_creation()
            if self.skills_creation_ok:
                self.bugs.append("(---) Skills control ok.")
            else:
                self.bugs.append("(???) Missing skills control")
            self.store_archetype()
            # Computing Stress
            self.compute_skills_stress()
            self.compute_attributes_stress()
            self.stress_remaining = int(self.stress_acquired) - self.stress_used

            temp = self.pure_skills_total.split(" ")
            arr = [int(a) for a in temp]
            arr[0] = self.pure_total(self.skills_weapons)
            arr[1] = self.pure_total(self.skills_generic)
            arr[2] = self.pure_total(self.skills_peculiar)
            arr[3] = self.pure_total(self.skills_specialized)
            arr[4] = self.pure_total(self.skills_knowledge)
            arr[5] = self.pure_total(self.skills_draconic)
            retemp = [str(a) for a in arr]
            self.pure_skills_total = " ".join(retemp)
            self.skills_map_str = json.dumps(self.skills_map)
            # print(json.dumps(self.skills_map["all"],indent=2))

    def store_archetype(self):
        if self.archetype_str == "{}":
            if self.skills_creation_ok:
                archetype = {}
                # skills_map = json.loads(self.skills_map_str)
                for k, v in self.skills_map["all"].items():
                    if v["category"] == 3:
                        archetype[k] = v
                self.archetype_str = json.dumps(archetype)
                print(f"Archetype for {self.name} updated.")
        else:
            print(f"Archetype already exists for [{self.name}].")

    def compute_attributes_stress(self):
        # Check Attributes
        starting_values = [8, 7, 7, 6, 6, 5, 5, 5, 5, 4, 4, 4]
        if self.old_creation_attributes:
            starting_values = [9, 8, 7, 6, 6, 5, 5, 5, 4, 4, 4, 3]
        arr = self.attributes.split(" ")
        current_attributes = [int(v) for v in arr]
        idx = 0
        while idx < 12:
            if starting_values[idx] in current_attributes:
                current_attributes.remove(starting_values[idx])
                starting_values[idx] = -1
            idx += 1
        starting_values = [a for a in starting_values if a != -1]
        # print(starting_values)
        starting_values.sort(reverse=True)
        current_attributes.sort(reverse=True)
        idx = 0
        attr_ok = True
        while idx < len(current_attributes):
            if current_attributes[idx] <= starting_values[idx]:
                attr_ok = False
            idx += 1
        if attr_ok:
            self.bugs.append("(---) Attributes control ok.")
            self.attributes_creation_ok = True
        else:
            self.bugs.append("(???) Attributes Error")
            self.attributes_creation_ok = False

        # print(current_attributes, starting_values)
        attr_stress = 0
        # Attr higher than expected
        while len(current_attributes) > 0:
            ca = current_attributes[0]
            bsv = starting_values[0]
            sv = bsv
            while sv < ca:
                attr_stress += sv + 6  # -(-5) +1
                sv += 1
            current_attributes.remove(ca)
            starting_values.remove(bsv)
        self.stress_used += attr_stress
        # print(f"Attributes stress {attr_stress}")

    def compute_skills_stress(self):
        stress = 0
        for k, v in self.skills_map["all"].items():
            self.skills_map["all"][k]["stress"] = 0
            if v["category"] == 4:  # ENHANCED
                next_val = int(self.value_for(k))
                cur = v['value']
                d = v['default']
                while cur < next_val:
                    cur += 1
                    s = cur - d
                    stress += s
                    self.skills_map["all"][k]["stress"] += s
            elif v["category"] == 2:  # LOW
                next_val = int(self.value_for(k))
                cur = v['default']
                d = v['default']
                while cur < next_val:
                    cur += 1
                    s = cur - d
                    stress += s
                    self.skills_map["all"][k]["stress"] += s
        self.stress_used = stress

    def pure_total(self, arr):
        temp = arr.split(" ")
        vector = [int(a) for a in temp]
        total = sum(vector)
        return total



    def value_shift(self,param,back):
        current_value = getattr(self, param)
        dataset = self.identify_value_by_name(param)
        if dataset:
            next_value_index = 0
            for k, v in enumerate(dataset):
                if v == current_value:
                    next_value_index = (k + back) % len(dataset)
            setattr(self, param, dataset[next_value_index])
            self.save()
        else:
            print(f"Unhandled value {param} for {self.type}")

