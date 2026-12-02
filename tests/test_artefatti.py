from unittest import skip

from django.test import TestCase
from main.models.artefatti import Artefatto


class ArtefattoTestCase(TestCase):
    def setUp(self):
        Artefatto.objects.create(name="Epée Rigolote", features="power1;3;a;§power2;3;a;§power3;1;e;")

    def test_creation(self):
        a = Artefatto.objects.get(name="Epée Rigolote")
        self.assertEqual(a.rid, "EPE_RIG_013")
        # self.assertGreaterEqual(len(a.gems),2)

    # @skip("Spells to be fixed")
    def test_scales_on_gem(self):
        a = Artefatto.objects.get(rid="EPE_RIG_013")
        gems = a.gems
        for gem in gems:
            scales = gem.scales
            for scale in scales:
                print(f"Gem Code: {gem.code} with purity {gem.purity} for scale [code:{scale.code} / power:{scale.power} / size:{scale.size}].")
