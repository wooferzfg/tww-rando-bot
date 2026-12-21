import asyncio
import unittest
from unittest.mock import call, patch

from randobot.generator import RandomizerPath
from randobot.handler import RandoHandler


class MockGenerator():
    def generate_seed(self, randomizer_path, permalink, prefix, generate_spoiler_log):
        raise Exception("Method not properly mocked")


def mock_generate_seed_standard(randomizer_path, permalink, prefix, generate_spoiler_log):
    return {
        "file_name": "FILENAME",
        "permalink": f"PERMA_{permalink}",
        "seed_hash": "SEED HASH",
        "spoiler_log_url": None,
    }


def mock_generate_seed_spoiler_log(
    randomizer_path,
    permalink,
    prefix,
    generate_spoiler_log,
):
    if not generate_spoiler_log:
        raise Exception("Did not generate spoiler log")

    return {
        "file_name": "FILENAME",
        "permalink": f"PERMA_{permalink}",
        "seed_hash": "SEED HASH",
        "spoiler_log_url": "SPOILER_LOG_URL",
    }


class MockLogger():
    def info(self, data):
        pass


def async_return(result):
    f = asyncio.Future()
    f.set_result(result)
    return f


async def wait_for_all_async_tasks():
    tasks = [
        t for t in asyncio.all_tasks() if t is not asyncio.current_task()
    ]
    await asyncio.gather(*tasks)


def create_rando_handler(generator, state):
    handler = RandoHandler(generator, logger=MockLogger(), conn=None, state=state)
    handler.room_setup()
    return handler


def get_mock_message_data():
    return {
        "is_monitor": True,
        "user": {"name": "test_user"},
    }


class TestHandler(unittest.IsolatedAsyncioTestCase):
    @patch("random.random", return_value=0.6123)
    @patch.object(MockGenerator, "generate_seed", side_effect=mock_generate_seed_standard)
    @patch.object(RandoHandler, "set_raceinfo", return_value=async_return(None))
    @patch.object(RandoHandler, "send_message", return_value=async_return(None))
    async def test_multiple_presets(self, mock_send_message, mock_set_raceinfo, mock_generate_seed, mock_random):
        generator = MockGenerator()
        state = {}
        handler = create_rando_handler(generator, state)
        await handler.ex_rollseed(["S4", "S5", "S6"], get_mock_message_data())

        self.assertEqual(mock_send_message.call_count, 4)
        mock_send_message.assert_has_calls([
            call("Rolling seed..."),
            call("Settings: s5"),
            call("Permalink: PERMA_MS4xMC4wAEEAFQMiAJPowAMMsACCcQ8AAMkHAQAA"),
            call("Seed Hash: SEED HASH"),
        ])

        self.assertEqual(mock_set_raceinfo.call_count, 2)
        mock_set_raceinfo.assert_has_calls([
            call("Settings: s5", False, False),
            call("PERMA_MS4xMC4wAEEAFQMiAJPowAMMsACCcQ8AAMkHAQAA | Seed Hash: SEED HASH", False, False),
        ])

        self.assertEqual(mock_generate_seed.call_count, 1)
        mock_generate_seed.assert_has_calls([
            call(
                randomizer_path=RandomizerPath.WWRANDO,
                permalink="MS4xMC4wAEEAFQMiAJPowAMMsACCcQ8AAMkHAQAA",
                prefix="test_user",
                generate_spoiler_log=False,
            ),
        ])

    @patch("random.random", return_value=0.6123)
    @patch.object(MockGenerator, "generate_seed", side_effect=mock_generate_seed_standard)
    @patch.object(RandoHandler, "set_raceinfo", return_value=async_return(None))
    @patch.object(RandoHandler, "send_message", return_value=async_return(None))
    async def test_presets_and_permalinks_preset_chosen(
        self,
        mock_send_message,
        mock_set_raceinfo,
        mock_generate_seed,
        mock_random,
    ):
        generator = MockGenerator()
        state = {}
        handler = create_rando_handler(generator, state)
        await handler.ex_rollseed([
            "s4",
            "s5",
            "MS4xMC4wAEEAFQsmANsMwQMcMAGCcQ8AAMkHAAAA",
            "MS4xMC4wAEEA//9/gtsMwQMcUAECAAAAAAkAAAAA",
        ], get_mock_message_data())

        self.assertEqual(mock_send_message.call_count, 4)
        mock_send_message.assert_has_calls([
            call("Rolling seed..."),
            call("Settings: s4"),
            call("Permalink: PERMA_MS4xMC4wAEEABQsiAAUAvgMcsAACAAAAAAGAIAAA"),
            call("Seed Hash: SEED HASH"),
        ])

        self.assertEqual(mock_set_raceinfo.call_count, 2)
        mock_set_raceinfo.assert_has_calls([
            call("Settings: s4", False, False),
            call("PERMA_MS4xMC4wAEEABQsiAAUAvgMcsAACAAAAAAGAIAAA | Seed Hash: SEED HASH", False, False),
        ])

        self.assertEqual(mock_generate_seed.call_count, 1)
        mock_generate_seed.assert_has_calls([
            call(
                randomizer_path=RandomizerPath.WWRANDO,
                permalink="MS4xMC4wAEEABQsiAAUAvgMcsAACAAAAAAGAIAAA",
                prefix="test_user",
                generate_spoiler_log=False,
            ),
        ])

    @patch("random.random", return_value=0.2789)
    @patch.object(MockGenerator, "generate_seed", side_effect=mock_generate_seed_standard)
    @patch.object(RandoHandler, "set_raceinfo", return_value=async_return(None))
    @patch.object(RandoHandler, "send_message", return_value=async_return(None))
    async def test_presets_and_permalinks_permalink_chosen(
        self,
        mock_send_message,
        mock_set_raceinfo,
        mock_generate_seed,
        mock_random,
    ):
        generator = MockGenerator()
        state = {}
        handler = create_rando_handler(generator, state)
        await handler.ex_rollseed([
            "s4",
            "s5",
            "MS4xMC4wAEEAFQsmANsMwQMcMAGCcQ8AAMkHAAAA",
            "MS4xMC4wAEEA//9/gtsMwQMcUAECAAAAAAkAAAAA",
        ], get_mock_message_data())

        self.assertEqual(mock_send_message.call_count, 4)
        mock_send_message.assert_has_calls([
            call("Rolling seed..."),
            call("Settings: MS4xMC4wAEEA//9/gtsMwQMcUAECAAAAAAkAAAAA"),
            call("Permalink: PERMA_MS4xMC4wAEEA//9/gtsMwQMcUAECAAAAAAkAAAAA"),
            call("Seed Hash: SEED HASH"),
        ])

        self.assertEqual(mock_set_raceinfo.call_count, 2)
        mock_set_raceinfo.assert_has_calls([
            call("Settings: MS4xMC4wAEEA//9/gtsMwQMcUAECAAAAAAkAAAAA", False, False),
            call("PERMA_MS4xMC4wAEEA//9/gtsMwQMcUAECAAAAAAkAAAAA | Seed Hash: SEED HASH", False, False),
        ])

        self.assertEqual(mock_generate_seed.call_count, 1)
        mock_generate_seed.assert_has_calls([
            call(
                randomizer_path=RandomizerPath.WWRANDO,
                permalink="MS4xMC4wAEEA//9/gtsMwQMcUAECAAAAAAkAAAAA",
                prefix="test_user",
                generate_spoiler_log=False,
            ),
        ])

    @patch("random.random", return_value=0.6123)
    @patch.object(RandoHandler, "send_message", return_value=async_return(None))
    async def test_invalid_preset(
        self,
        mock_send_message,
        mock_random,
    ):
        generator = MockGenerator()
        state = {}
        handler = create_rando_handler(generator, state)
        with self.assertRaises(Exception):
            await handler.ex_rollseed([
                "s6",
                "invalidpreset",
                "s4",
            ], get_mock_message_data())

        self.assertEqual(mock_send_message.call_count, 2)
        mock_send_message.assert_has_calls([
            call("Rolling seed..."),
            call("Invalid preset: \"invalidpreset\""),
        ])

    @patch("random.random", return_value=0.6123)
    @patch.object(RandoHandler, "send_message", return_value=async_return(None))
    async def test_multiple_invalid_presets(
        self,
        mock_send_message,
        mock_random,
    ):
        generator = MockGenerator()
        state = {}
        handler = create_rando_handler(generator, state)
        with self.assertRaises(Exception):
            await handler.ex_rollseed([
                "s6",
                "invalidpreset",
                "invalidpreset2",
                "s4",
            ], get_mock_message_data())

        self.assertEqual(mock_send_message.call_count, 2)
        mock_send_message.assert_has_calls([
            call("Rolling seed..."),
        ])

        second_message = mock_send_message.call_args_list[1][0][0]
        self.assertTrue("Invalid presets: " in second_message)
        self.assertTrue("\"invalidpreset2\"" in second_message)
        self.assertTrue("\"invalidpreset\"" in second_message)

    @patch.object(MockGenerator, "generate_seed", side_effect=mock_generate_seed_standard)
    @patch.object(RandoHandler, "set_raceinfo", return_value=async_return(None))
    @patch.object(RandoHandler, "send_message", return_value=async_return(None))
    async def test_rolldevseed(self, mock_send_message, mock_set_raceinfo, mock_generate_seed):
        generator = MockGenerator()
        state = {}
        handler = create_rando_handler(generator, state)
        await handler.ex_rolldevseed([], get_mock_message_data())

        self.assertEqual(mock_send_message.call_count, 6)
        permalink = "eJxLSS2LL0nMy8o31jPUMzTQM9czjk8xNkgxMk9mcGS4//1Tc+mHA/HnJOY/kNiv9INfkeHfX/4/wgYMDA5PT/3n/K/J/ceehUGg4Ub9f3v/nE32d0rsjf//L663/v+fg5UBBBy8liYysDEJKDRdnfGzJYFHgIGJkYkFIsUgzODAWMCgxMMBAMVjLfw="  # noqa: E501
        mock_send_message.assert_has_calls([
            call("Rolling seed..."),
            call(f"Permalink: PERMA_{permalink}"),
            call("Seed Hash: SEED HASH"),
            call("Please note that this seed uses the dev build of the randomizer."),
            call("Download: https://github.com/tanjo3/wwrando/releases/tag/dev_tanjo3.1.10.7.3"),
            call("Tracker: https://wooferzfg.me/tww-rando-tracker/s9-tournament"),
        ])

        self.assertEqual(mock_set_raceinfo.call_count, 1)
        mock_set_raceinfo.assert_has_calls([
            call(f"PERMA_{permalink} | Seed Hash: SEED HASH", False, False),
        ])

        self.assertEqual(mock_generate_seed.call_count, 1)
        mock_generate_seed.assert_has_calls([
            call(
                randomizer_path=RandomizerPath.WWRANDO_DEV,
                permalink=permalink,
                prefix="test_user",
                generate_spoiler_log=False,
            )
        ])

    @patch.object(MockGenerator, "generate_seed", side_effect=mock_generate_seed_standard)
    @patch.object(RandoHandler, "set_raceinfo", return_value=async_return(None))
    @patch.object(RandoHandler, "send_message", return_value=async_return(None))
    async def test_rolldevseed_other_permalink(self, mock_send_message, mock_set_raceinfo, mock_generate_seed):
        generator = MockGenerator()
        state = {}
        handler = create_rando_handler(generator, state)
        await handler.ex_rolldevseed(["miniblins-s3"], get_mock_message_data())

        self.assertEqual(mock_send_message.call_count, 6)
        permalink = "eJxLSS2LL0nMy8o31jPUMzTQM9czjk8xNkgxMk9mcGToNEhgYGAwZGGQcGAgEjggkWAWlzKYVmDqlPjRosDCwMDEyMSiICDEwLAArogDAA12DiI="  # noqa: E501
        mock_send_message.assert_has_calls([
            call("Rolling seed..."),
            call(f"Permalink: PERMA_{permalink}"),
            call("Seed Hash: SEED HASH"),
            call("Please note that this seed uses the dev build of the randomizer."),
            call("Download: https://github.com/tanjo3/wwrando/releases/tag/dev_tanjo3.1.10.7.3"),
            call("Tracker: https://wooferzfg.me/tww-rando-tracker/wwrando-dev-tanjo3"),
        ])

        self.assertEqual(mock_set_raceinfo.call_count, 1)
        mock_set_raceinfo.assert_has_calls([
            call(f"PERMA_{permalink} | Seed Hash: SEED HASH", False, False),
        ])

        self.assertEqual(mock_generate_seed.call_count, 1)
        mock_generate_seed.assert_has_calls([
            call(
                randomizer_path=RandomizerPath.WWRANDO_DEV,
                permalink=permalink,
                prefix="test_user",
                generate_spoiler_log=False,
            )
        ])

    @patch.object(MockGenerator, "generate_seed", side_effect=mock_generate_seed_standard)
    @patch.object(RandoHandler, "set_raceinfo", return_value=async_return(None))
    @patch.object(RandoHandler, "send_message", return_value=async_return(None))
    async def test_miniblins(self, mock_send_message, mock_set_raceinfo, mock_generate_seed):
        generator = MockGenerator()
        state = {}
        handler = create_rando_handler(generator, state)
        await handler.ex_miniblins([], get_mock_message_data())

        self.assertEqual(mock_send_message.call_count, 6)
        permalink = "eJxLSS2LL0nMy8o31jPUMzTQM9czjk8xNkgxMk9mcGQ4uyGBgaHBkIVBwkGAARMwYgoJRIApBwEOBg4Ii8sYTCsc6pD40aLAwsDAxMjEoiAgxMCwAKpHiYEDALwOELA="  # noqa: E501
        mock_send_message.assert_has_calls([
            call("Rolling seed..."),
            call(f"Permalink: PERMA_{permalink}"),
            call("Seed Hash: SEED HASH"),
            call("Please note that this seed uses the dev build of the randomizer."),
            call("Download: https://github.com/tanjo3/wwrando/releases/tag/dev_tanjo3.1.10.7.3"),
            call("Tracker: https://wooferzfg.me/tww-rando-tracker/wwrando-dev-tanjo3"),
        ])

        self.assertEqual(mock_set_raceinfo.call_count, 1)
        mock_set_raceinfo.assert_has_calls([
            call(f"PERMA_{permalink} | Seed Hash: SEED HASH", False, False),
        ])

        self.assertEqual(mock_generate_seed.call_count, 1)
        mock_generate_seed.assert_has_calls([
            call(
                randomizer_path=RandomizerPath.WWRANDO_DEV,
                permalink=permalink,
                prefix="test_user",
                generate_spoiler_log=False,
            )
        ])

    @patch.object(MockGenerator, "generate_seed", side_effect=mock_generate_seed_standard)
    @patch.object(RandoHandler, "set_raceinfo", return_value=async_return(None))
    @patch.object(RandoHandler, "send_message", return_value=async_return(None))
    async def test_s9(self, mock_send_message, mock_set_raceinfo, mock_generate_seed):
        generator = MockGenerator()
        state = {}
        handler = create_rando_handler(generator, state)
        await handler.ex_s9([], get_mock_message_data())

        self.assertEqual(mock_send_message.call_count, 6)
        permalink = "eJxLSS2LL0nMy8o31jPUMzTQM9czjk8xNkgxMk9mcGS4//1Tc+mHA/HnJOY/kNiv9INfkeHfX/4/wgYMDA5PT/3n/K/J/ceehUGg4Ub9f3v/nE32d0rsjf//L663/v+fg5UBBBy8liYysDEJKDRdnfGzJYFHgIGJkYkFIsUgzODAWMCgxMMBAMVjLfw="  # noqa: E501
        mock_send_message.assert_has_calls([
            call("Rolling seed..."),
            call(f"Permalink: PERMA_{permalink}"),
            call("Seed Hash: SEED HASH"),
            call("Please note that this seed uses the dev build of the randomizer."),
            call("Download: https://github.com/tanjo3/wwrando/releases/tag/dev_tanjo3.1.10.7.3"),
            call("Tracker: https://wooferzfg.me/tww-rando-tracker/s9-tournament"),
        ])

        self.assertEqual(mock_set_raceinfo.call_count, 1)
        mock_set_raceinfo.assert_has_calls([
            call(f"PERMA_{permalink} | Seed Hash: SEED HASH", False, False),
        ])

        self.assertEqual(mock_generate_seed.call_count, 1)
        mock_generate_seed.assert_has_calls([
            call(
                randomizer_path=RandomizerPath.WWRANDO_DEV,
                permalink=permalink,
                prefix="test_user",
                generate_spoiler_log=False,
            )
        ])

    @patch("asyncio.sleep", return_value=async_return(None))
    @patch("random.random", return_value=0.6123)
    @patch.object(MockGenerator, "generate_seed", side_effect=mock_generate_seed_spoiler_log)
    @patch.object(RandoHandler, "set_raceinfo", return_value=async_return(None))
    @patch.object(RandoHandler, "send_message", return_value=async_return(None))
    async def test_startspoilerlograce(
        self,
        mock_send_message,
        mock_set_raceinfo,
        mock_generate_seed,
        mock_random,
        mock_sleep,
    ):
        generator = MockGenerator()
        state = {}
        handler = create_rando_handler(generator, state)
        await handler.ex_startspoilerlograce([], get_mock_message_data())

        await wait_for_all_async_tasks()

        self.assertEqual(mock_send_message.call_count, 13)
        mock_send_message.assert_has_calls([
            call("Settings: preset-d (Lookout Platforms and Rafts)"),
            call("Rolling seed..."),
            call("Seed rolled!"),
            call("Preparation stage starts in 15 seconds..."),
            call("5..."),
            call("4..."),
            call("3..."),
            call("2..."),
            call("1..."),
            call("You have 60 minutes to prepare your route!"),
            call("Spoiler Log: SPOILER_LOG_URL"),
            call("Example Permalink: MS4xMC4wAEEAFwcmAgEAoAMUsAACAAAAAAGAAAAA"),
            call("Warning: The seed from this permalink does not match the actual permalink!")
        ])

        self.assertEqual(mock_set_raceinfo.call_count, 1)
        mock_set_raceinfo.assert_has_calls([
            call("Settings: preset-d (Lookout Platforms and Rafts)", False, False),
        ])

        self.assertEqual(mock_generate_seed.call_count, 1)
        mock_generate_seed.assert_has_calls([
            call(
                randomizer_path=RandomizerPath.WWRANDO,
                permalink="MS4xMC4wAEEAFwcmAgEAoAMUsAACAAAAAAGAAAAA",
                prefix="test_user",
                generate_spoiler_log=True,
            ),
        ])

        self.assertEqual(state["spoiler_log_seed_rolled"], True)
        self.assertEqual(state["example_permalink"], "MS4xMC4wAEEAFwcmAgEAoAMUsAACAAAAAAGAAAAA")
        self.assertEqual(state["permalink"], "PERMA_MS4xMC4wAEEAFwcmAgEAoAMUsAACAAAAAAGAAAAA")
        self.assertEqual(state["spoiler_log_url"], "SPOILER_LOG_URL")
        self.assertEqual(state["seed_hash"], "SEED HASH")
        self.assertEqual(state["file_name"], "FILENAME")

    @patch("asyncio.sleep", return_value=async_return(None))
    @patch.object(MockGenerator, "generate_seed", side_effect=mock_generate_seed_spoiler_log)
    @patch.object(RandoHandler, "set_raceinfo", return_value=async_return(None))
    @patch.object(RandoHandler, "send_message", return_value=async_return(None))
    async def test_startspoilerlogtimer(self, mock_send_message, mock_set_raceinfo, mock_generate_seed, mock_sleep):
        generator = MockGenerator()
        state = {}
        handler = create_rando_handler(generator, state)
        await handler.ex_startspoilerlogtimer([], get_mock_message_data())

        await wait_for_all_async_tasks()

        self.assertEqual(mock_send_message.call_count, 7)
        mock_send_message.assert_has_calls([
            call("Preparation stage starts in 15 seconds..."),
            call("5..."),
            call("4..."),
            call("3..."),
            call("2..."),
            call("1..."),
            call("You have 60 minutes to prepare your route!"),
        ])

        mock_set_raceinfo.assert_not_called()
        mock_generate_seed.assert_not_called()

        self.assertEqual(state["spoiler_log_seed_rolled"], True)
        self.assertEqual(state["example_permalink"], None)
        self.assertEqual(state["permalink"], None)
        self.assertEqual(state["spoiler_log_url"], None)
        self.assertEqual(state["seed_hash"], None)
        self.assertEqual(state["file_name"], None)

    @patch("asyncio.sleep", return_value=async_return(None))
    @patch.object(MockGenerator, "generate_seed", side_effect=mock_generate_seed_spoiler_log)
    @patch.object(RandoHandler, "set_raceinfo", return_value=async_return(None))
    @patch.object(RandoHandler, "send_message", return_value=async_return(None))
    async def test_startdevspoilerlograce(self, mock_send_message, mock_set_raceinfo, mock_generate_seed, mock_sleep):
        generator = MockGenerator()
        state = {}
        handler = create_rando_handler(generator, state)
        await handler.ex_startdevspoilerlograce([], get_mock_message_data())

        await wait_for_all_async_tasks()

        self.assertEqual(mock_send_message.call_count, 15)
        permalink = "eJxLSS2LL0nMy8o31jPUMzTQM9czjk8xNkgxMk9mcGS4//1Tc+mHA/HnJOY/kNiv9INfkeHfX/4/wgYMDA5PT/3n/K/J/ceehUGg4Ub9f3v/nE32d0rsjf//L663/v+fg5UBBBy8liYysDEJKDRdnfGzJYFHgIGJkYkFIsUgzODAWMCgxMMAAMVbLfQ="  # noqa: E501
        mock_send_message.assert_has_calls([
            call("Rolling seed..."),
            call("Seed rolled!"),
            call('Please note that this seed uses the dev build of the randomizer.'),
            call("Download: https://github.com/tanjo3/wwrando/releases/tag/dev_tanjo3.1.10.7.3"),
            call("Tracker: https://wooferzfg.me/tww-rando-tracker/wwrando-dev-tanjo3"),
            call("Preparation stage starts in 15 seconds..."),
            call("5..."),
            call("4..."),
            call("3..."),
            call("2..."),
            call("1..."),
            call("You have 60 minutes to prepare your route!"),
            call("Spoiler Log: SPOILER_LOG_URL"),
            call(f"Example Permalink: {permalink}"),
            call("Warning: The seed from this permalink does not match the actual permalink!")
        ])

        mock_set_raceinfo.assert_not_called()

        self.assertEqual(mock_generate_seed.call_count, 1)
        mock_generate_seed.assert_has_calls([
            call(
                randomizer_path=RandomizerPath.WWRANDO_DEV,
                permalink=permalink,
                prefix="test_user",
                generate_spoiler_log=True,
            ),
        ])

        self.assertEqual(state["spoiler_log_seed_rolled"], True)
        self.assertEqual(state["example_permalink"], permalink)
        self.assertEqual(state["permalink"], f"PERMA_{permalink}")
        self.assertEqual(state["spoiler_log_url"], "SPOILER_LOG_URL")
        self.assertEqual(state["seed_hash"], "SEED HASH")
        self.assertEqual(state["file_name"], "FILENAME")

    @patch("asyncio.sleep", return_value=async_return(None))
    @patch.object(MockGenerator, "generate_seed", side_effect=mock_generate_seed_spoiler_log)
    @patch.object(RandoHandler, "set_raceinfo", return_value=async_return(None))
    @patch.object(RandoHandler, "send_message", return_value=async_return(None))
    async def test_randomsettings(self, mock_send_message, mock_set_raceinfo, mock_generate_seed, mock_sleep):
        generator = MockGenerator()
        state = {}
        handler = create_rando_handler(generator, state)
        await handler.ex_randomsettings([], get_mock_message_data())

        await wait_for_all_async_tasks()

        self.assertEqual(mock_send_message.call_count, 4)
        mock_send_message.assert_has_calls([
            call("Rolling seed..."),
            call("Permalink: PERMA_eJwLCjbSM9Azjrc0N0k2NjNjCMgvKM1JLHIsLi7NzcxLj8ovSmRgfP2gcf8cQ7uDhnWuH+SdGP78lv+hnsDA0HBq6n/hf8FiP+o5GBQYNv7/Vz/vRkr9jpd1af/+P/9X9u+/IBcDCBwwYGBmVNswq76BQY2hgekBw4f//AAs6zFv"),  # noqa: E501
            call("Seed Hash: SEED HASH"),
            call(
                "Please note that this seed uses the Random Settings RS2.0.3_974c366 "
                "build of the randomizer. "
                "Download: https://github.com/sizival/wwrando/releases/tag/rs-dev-build-RS2.0.3_974c366 "
                "Tracker: https://sizival.github.io/tww-rando-tracker/rs-wwrando-dev-tanjo3/"
            ),

        ])

        self.assertEqual(mock_set_raceinfo.call_count, 1)
        mock_set_raceinfo.assert_has_calls([
            call("PERMA_eJwLCjbSM9Azjrc0N0k2NjNjCMgvKM1JLHIsLi7NzcxLj8ovSmRgfP2gcf8cQ7uDhnWuH+SdGP78lv+hnsDA0HBq6n/hf8FiP+o5GBQYNv7/Vz/vRkr9jpd1af/+P/9X9u+/IBcDCBwwYGBmVNswq76BQY2hgekBw4f//AAs6zFv | Seed Hash: SEED HASH", False, False),  # noqa: E501
        ])

        self.assertEqual(mock_generate_seed.call_count, 1)
        mock_generate_seed.assert_has_calls([
            call(
                randomizer_path=RandomizerPath.WWRANDO_RANDOM_SETTINGS,
                permalink="eJwLCjbSM9Azjrc0N0k2NjNjCMgvKM1JLHIsLi7NzcxLj8ovSmRgfP2gcf8cQ7uDhnWuH+SdGP78lv+hnsDA0HBq6n/hf8FiP+o5GBQYNv7/Vz/vRkr9jpd1af/+P/9X9u+/IBcDCBwwYGBmVNswq76BQY2hgekBw4f//AAs6zFv",  # noqa: E501
                prefix="test_user",
                generate_spoiler_log=True,
            ),
        ])

        self.assertEqual(state["example_permalink"], "eJwLCjbSM9Azjrc0N0k2NjNjCMgvKM1JLHIsLi7NzcxLj8ovSmRgfP2gcf8cQ7uDhnWuH+SdGP78lv+hnsDA0HBq6n/hf8FiP+o5GBQYNv7/Vz/vRkr9jpd1af/+P/9X9u+/IBcDCBwwYGBmVNswq76BQY2hgekBw4f//AAs6zFv")  # noqa: E501
        self.assertEqual(state["permalink"], "PERMA_eJwLCjbSM9Azjrc0N0k2NjNjCMgvKM1JLHIsLi7NzcxLj8ovSmRgfP2gcf8cQ7uDhnWuH+SdGP78lv+hnsDA0HBq6n/hf8FiP+o5GBQYNv7/Vz/vRkr9jpd1af/+P/9X9u+/IBcDCBwwYGBmVNswq76BQY2hgekBw4f//AAs6zFv")  # noqa: E501
        self.assertEqual(state["random_settings_spoiler_log_url"], "SPOILER_LOG_URL")
        self.assertEqual(state["random_settings_spoiler_log_unlocked"], False)
        self.assertEqual(state["seed_hash"], "SEED HASH")


if __name__ == "__main__":
    unittest.main()
