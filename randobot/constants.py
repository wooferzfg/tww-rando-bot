from collections import OrderedDict
from enum import Enum


class SeedType(Enum):
    STANDARD = 1
    SPOILER_LOG = 2
    RANDOM_SETTINGS = 3


STANDARD_PERMALINKS = OrderedDict([
    ("s6",           "MS4xMC4wAEEAFwMiAHPowgMMsACCcQ8AAMkHAAAA"),
    ("s5",           "MS4xMC4wAEEAFQMiAJPowAMMsACCcQ8AAMkHAQAA"),
    ("s4",           "MS4xMC4wAEEABQsiAAUAvgMcsAACAAAAAAGAIAAA"),
    ("miniblins-s1", "MS4xMC4wAEEABwMCAHOGwAMMcADC+Q8AAskPKQAG"),
    ("co-op",        "MS4xMC4wAEEAFQsmANsMwQMcMAGCcQ8AAMkHAAAA"),
    ("allsanity",    "MS4xMC4wAEEA//9/gtsMwQMcUAECAAAAAAkAAAAA"),
    ("s3",           "MS4xMC4wAEEAFwMEAAQAvhMM8AADAAAAAAGAIAAA"),
])

STANDARD_DEFAULT = ["s6"]

SPOILER_LOG_PERMALINKS = OrderedDict([
    ("preset-a",  "MS4xMC4wAEEANwMmAgEAoAMUsAACAAAAAAGAAAAA"),
    ("preset-b",  "MS4xMC4wAEEAF2MmggEAoAMUsAACAAAAAAGAAAAA"),
    ("preset-c",  "MS4xMC4wAEEAFwMmAgEAoAMksAACAAAAAAGAAAAA"),
    ("preset-d",  "MS4xMC4wAEEAFwcmAgEAoAMUsAACAAAAAAGAAAAA"),
    ("preset-e",  "MS4xMC4wAEEAFwNmAgEAoAMU8AACAAAAAAGAAAAA"),
    ("preset-f",  "MS4xMC4wAEEAHwsmAgEAoAMUsAACAAAAAAGAAAAA"),
    ("s1",        "MS4xMC4wAEEAFwMGAgEAoAMEsAACAAAAAAGAIAAA"),
    ("allsanity", "MS4xMC4wAEEA//9/ggMAoAMUUAECAAAAAAEAAAAA"),
])

SETTINGS_DESCRIPTIONS = OrderedDict([
    ("preset-a",  "Long Sidequests"),
    ("preset-b",  "Triforce Charts, Big Octos and Gunboats"),
    ("preset-c",  "Swordless"),
    ("preset-d",  "Lookout Platforms and Rafts"),
    ("preset-e",  "4 Dungeon Race Mode, Key-Lunacy"),
    ("preset-f",  "Combat Secret Caves, Submarines"),
])

SPOILER_LOG_DEFAULT = ["preset-a", "preset-b", "preset-c", "preset-d", "preset-e", "preset-f"]
DEFAULT_PLANNING_TIME = 60
MINIMUM_PLANNING_TIME = 20

DEV_PERMALINKS = OrderedDict([
    ("s9", "eJxLSS2LL0nMy8o31jPUMzTQM9czjk8xNkgxMk9mcGS4//1Tc+mHA/HnJOY/kNiv9INfkeHfX/4/wgYMDA5PT/3n/K/J/ceehUGg4Ub9f3v/nE32d0rsjf//L663/v+fg5UBBBy8liYysDEJKDRdnfGzJYFHgIGJkYkFIsUgzODAWMCgxMMBAMVjLfw="),  # noqa: E501
    ("miniblins", "eJxLSS2LL0nMy8o31jPUMzTQM9czjk8xNkgxMk9mcGQ4uyGBgaHBkIVBwkGAARMwYgoJRIApBwEOBg4Ii8sYTCsc6pD40aLAwsDAxMjEoiAgxMCwAKpHiYEDALwOELA="),  # noqa: E501
    ("miniblins-s3", "eJxLSS2LL0nMy8o31jPUMzTQM9czjk8xNkgxMk9mcGToNEhgYGAwZGGQcGAgEjggkWAWlzKYVmDqlPjRosDCwMDEyMSiICDEwLAArogDAA12DiI="),  # noqa: E501
    ("miniblins-s2", "eJxLSS2LL0nMy8o31jPUMzTQM9czjk8xNkgxMk9mcGTwNXBgoBA4cCmDaQWmTo5fLQoiDAxMjEwsCgJCDAwLoEqYGDgAmSoMvQ=="),  # noqa: E501
    ("miniblins-s1", "eJxLSS2LL0nMy8o31jPUMzTQM9czjk8xNkgxMk9mcGSINHBgQAAFBhTAxIAGAgQYWMDiCgwNcLUOXMoJYM1MZzl+tSiIAOUZmVgUBIQYGBbAdXIAAPoQDrM="),  # noqa: E501
])
DEV_DEFAULT = ["s9"]
MINIBLINS_DEFAULT = ["miniblins"]

DEV_SL_PERMALINKS = OrderedDict([
    ("s9", "eJxLSS2LL0nMy8o31jPUMzTQM9czjk8xNkgxMk9mcGS4//1Tc+mHA/HnJOY/kNiv9INfkeHfX/4/wgYMDA5PT/3n/K/J/ceehUGg4Ub9f3v/nE32d0rsjf//L663/v+fg5UBBBy8liYysDEJKDRdnfGzJYFHgIGJkYkFIsUgzODAWMCgxMMAAMVbLfQ="),  # noqa: E501
    ("miniblins", "eJxLSS2LL0nMy8o31jPUMzTQM9czjk8xNkgxMk9mcGQ4uyGBgaHBkIVBwkGAARMwYgoJRIApBwEOBg4Ii8sYTCsc6pD40aLAwsDAxMjEoiAgxMCwAKpHiYEBALwGEKg="),  # noqa: E501
    ("miniblins-s3", "eJxLSS2LL0nMy8o31jPUMzTQM9czjk8xNkgxMk9mcGToNEhgYGAwZGGQcGAgEjggkWAWlzKYVmDqlPjRosDCwMDEyMSiICDEwLAAoQsADW4OGg=="),  # noqa: E501
    ("miniblins-s2", "eJxLSS2LL0nMy8o31jPUMzTQM9czjk8xNkgxMk9mcGTwNXBgoBA4cCmDaQWmTo5fLQoiDAxMjEwsCgJCDAwLoEqYGBgAmSIMtQ=="),  # noqa: E501
    ("miniblins-s1", "eJxLSS2LL0nMy8o31jPUMzTQM9czjk8xNkgxMk9mcGSINHBgQAAFBhTAxIAGAgQYWMDiCgwNcLUOXMoJYM1MZzl+tSiIAOUZmVgUBIQYGBYgtAIA+ggOqw=="),  # noqa: E501
])
DEV_SL_DEFAULT = ["s9"]

DEV_DOWNLOAD = "https://github.com/tanjo3/wwrando/releases/tag/dev_tanjo3.1.10.7.3"
DEV_TRACKER = "https://wooferzfg.me/tww-rando-tracker/wwrando-dev-tanjo3"
S9_TOURNAMENT_TRACKER = "https://wooferzfg.me/tww-rando-tracker/s9-tournament"

RS_VERSION = "RS2.0.3_974c366"
RS_DOWNLOAD = "https://github.com/sizival/wwrando/releases/tag/rs-dev-build-RS2.0.3_974c366"
RS_TRACKER = "https://sizival.github.io/tww-rando-tracker/rs-wwrando-dev-tanjo3/"
RS_DEFAULT = ["default-progression"]
RS_PERMALINKS = OrderedDict([
    ("default-progression", "eJwLCjbSM9Azjrc0N0k2NjNjCMgvKM1JLHIsLi7NzcxLj8ovSmRgfP2gcf8cQ7uDhnWuH+SdGP78lv+hnsDA0HBq6n/hf8FiP+o5GBQYNv7/Vz/vRkr9jpd1af/+P/9X9u+/IBcDCBwwYGBmVNswq76BQY2hgekBw4f//AAs6zFv"),  # noqa: E501
    ("default-both",        "eJwLCjbSM9Azjrc0N0k2NjNjCMgvKM1JLHIsLi7NzcxLj8ovSmRgff2gcf8cQ7uDhnWuH+SdGP78lv+hnsDA0HBq6n/hf8FiP+o5GBQYNv7/Vz/vRkr9jpd1af/+P/9X9u+/IBcDCDhINDQyfPzxnxkALFAuzg=="),  # noqa: E501
    ("pairings",            "eJwLCjbSM9Azjrc0N0k2NjNjCMgvKM1JLHIsLi7NzcxLj8ovSmRgf/2gcf8cQ7uDhnWuH+SdGP78lv+hnsDA0HBq6n/hf8FiP+o5GBQYNv7/Vz/vRkr9jpd1af/+P/9X9u+/IBcDCDhINDQybG6++ke4ydCBgYOFQwAsLHCAhSGAQYbh339GAOr/M1Q="),  # noqa: E501
    ("season-roulette",     "eJwLCjbSM9Azjrc0N0k2NjNjCMgvKM1JLHIsLi7NzcxLj8ovSmTgBADJswtr"),
    ("guest-ofc2000alex",   "eJwLCjbSM9Azjrc0N0k2NjNjCMgvKM1JLHIsLi7NzcxLj8ovSmRgfv2gcf8cQ7uDhnWuH+SdGP78lv+hnsDA0HBq6n/hf8FiP+o5GBQYNv7/Vz/vRkr9jpd1af/+P/9X9u+/IBcDCBwwYGBmLPrPyDSDgYGrgfnAf3sAx8cwEw=="),  # noqa: E501
])

BANNABLE_PRESETS = SPOILER_LOG_DEFAULT

MINIMUM_BREAK_DURATION = 5
MINIMUM_BREAK_INTERVAL = 60

PERMALINK_PREFIXES = ["MS4", "eJx", "UlM"]
