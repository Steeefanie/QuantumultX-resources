"""以常见实际命名检验地区归类，避免城市名遗漏或将状态条目当作节点。"""
import re
import unittest

from config_templates import REGIONS, region_regex


def groups(name):
    return {label for _,label,expression,_ in REGIONS if re.search(region_regex(expression),name)}


class RegionNamesTests(unittest.TestCase):
    def test_popular_cities_without_country_names(self):
        examples = {
            'Taipei 01':'Taiwan','台北 02':'Taiwan','臺北 03':'Taiwan',
            'LosAngeles 01':'United States','Los Angeles 02':'United States','洛杉磯 03':'United States',
            'SanJose 01':'United States','San Jose 02':'United States',
            'Seattle 01':'United States','New_York 01':'United States','纽约 02':'United States',
            'Toronto 01':'Canada','Vancouver 01':'Canada','溫哥華 02':'Canada',
            'Sydney 01':'Australia','Melbourne 01':'Australia','墨尔本 02':'Australia',
            'Frankfurt 01':'Germany','Berlin 01':'Germany','法蘭克福 02':'Germany',
            '伦敦 01':'United Kingdom','Paris 01':'France',
            'Amsterdam 01':'Netherlands','Milan 01':'Italy','Rome 02':'Italy',
            'Madrid 01':'Spain','Barcelona 02':'Spain',
            'Buenos Aires 01':'Argentina','Sao Paulo 01':'Brazil','Santiago 01':'Chile',
            'Mumbai 01':'India','Tel Aviv 01':'Israel','Bangkok 01':'Thailand',
            'Ho Chi Minh 01':'Vietnam','Hanoi 02':'Vietnam','Kuala Lumpur 01':'Malaysia',
            '🇿🇦 Johannesburg | 01':'South Africa','Johannesburg 01':'South Africa','Cape Town 02':'South Africa',
        }
        for name,expected in examples.items():
            with self.subTest(name=name): self.assertEqual(groups(name),{expected})

    def test_country_names_codes_and_flags_remain_compatible(self):
        examples = [('Hong Kong 01','Hong Kong'),('Tokyo 01','Japan'),('🇸🇬 01','Singapore'),
                    ('Korean 01','South Korea'),('🇮🇩 01','Indonesia'),('印度尼西亚 01','Indonesia'),
                    ('TR 01','Turkey'),('US-01','United States'),
                    ('🇳🇱 Netherlands | 01','Netherlands'),('🇮🇹 Italy | 01','Italy'),
                    ('🇪🇸 Spain | 01','Spain'),('🇦🇷 Argentina | 01','Argentina'),
                    ('🇧🇷 Brazil | 01','Brazil'),('🇨🇱 Chile | 01','Chile'),
                    ('🇮🇳 India | 01','India'),('🇮🇱 Israel | 01','Israel'),
                    ('🇹🇭 Thailand | 01','Thailand'),('🇻🇳 Vietnam | 01','Vietnam'),
                    ('🇲🇾 Malaysia | 01','Malaysia'),('South Africa 01','South Africa')]
        for name,expected in examples:
            with self.subTest(name=name): self.assertEqual(groups(name),{expected})

    def test_status_items_and_ordinary_words_do_not_become_regions(self):
        for name in ('Taipei 剩余流量','LosAngeles Quota','Vancouver Expire',
                     '[BETA-1] HongKong [0.1x]','HongKong Beta 01','US beta',
                     'candidate','shadow','judge','chrome','indiana','aroma'):
            with self.subTest(name=name): self.assertEqual(groups(name),set())
        self.assertEqual(groups('Canada Tibetan 01'),{'Canada'})
