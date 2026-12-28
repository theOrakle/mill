"""Tests for the Mill API client's failure handling."""
from __future__ import annotations

import json
from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from pytest_homeassistant_custom_component.test_util.aiohttp import AiohttpClientMocker

from custom_components.mill.api import (
    MillApiClient,
    MillApiClientAuthenticationError,
    MillApiClientCommunicationError,
)


def _client(hass: HomeAssistant) -> MillApiClient:
    client = MillApiClient("u", "p", async_get_clientsession(hass), "tok")
    client.devices = ["dev1"]
    return client


def _fake_ws(payload: dict):
    ws = MagicMock()
    ws.recv = AsyncMock(return_value=json.dumps(payload))
    connection = MagicMock()
    connection.__aenter__ = AsyncMock(return_value=ws)
    connection.__aexit__ = AsyncMock(return_value=False)
    return connection


async def test_impact_failure_does_not_fail_the_poll(hass: HomeAssistant) -> None:
    """A timeout on the energy-history call keeps the device data flowing."""
    client = _client(hass)
    client._last_impact = {"impactEnergyTotalKwh": 12.5}
    with (
        patch.object(client, "async_update_token", AsyncMock()),
        patch.object(client, "async_load_devices", AsyncMock()),
        patch.object(client, "async_get_carbon_status", AsyncMock(return_value={})),
        patch.object(
            client,
            "async_get_impact_metrics",
            AsyncMock(side_effect=MillApiClientCommunicationError("slow")),
        ),
        patch("custom_components.mill.api.websockets.connect", return_value=_fake_ws({"a": 1})),
    ):
        data = await client.async_get_data()
    assert data == {"dev1": {"a": 1, "impactEnergyTotalKwh": 12.5}}


async def test_error_names_the_failing_request(
    hass: HomeAssistant, aioclient_mock: AiohttpClientMocker
) -> None:
    """Failures say which request broke, without leaking query strings."""
    aioclient_mock.get(
        "https://example.test/feature_data/u1?secret=1", exc=TimeoutError()
    )
    client = _client(hass)
    with pytest.raises(MillApiClientCommunicationError) as err:
        await client._api_wrapper("get", "https://example.test/feature_data/u1?secret=1")
    assert "example.test/feature_data/u1" in str(err.value)
    assert "secret" not in str(err.value)


@pytest.mark.parametrize(
    ("hours", "status"),
    [(0, "good"), (649.9, "good"), (650, "running_low"), (720, "expired"), (828.5, "expired")],
)
async def test_carbon_status_is_graded_by_mills_ranges(
    hass: HomeAssistant, aioclient_mock: AiohttpClientMocker, hours: float, status: str
) -> None:
    """Hours are compared with the ranges Mill sends alongside them."""
    aioclient_mock.get(
        "https://cloud.api.mill.com/v1/u1/carbon_status",
        json={
            "devices_carbon_data": [
                {
                    "device_id": "dev1",
                    "latest_sum_hip_hours": hours,
                    "running_low_range": {"lower_bound": 650, "upper_bound": 720},
                    "expired_range": {"lower_bound": 720, "upper_bound": None},
                }
            ]
        },
    )
    client = _client(hass)
    client.userId = "u1"
    assert await client.async_get_carbon_status() == {
        "dev1": {"carbonFilterHours": hours, "carbonFilterStatus": status}
    }


async def test_carbon_failure_does_not_fail_the_poll(hass: HomeAssistant) -> None:
    """A rejected carbon request keeps the last values and does not ask to re-auth."""
    client = _client(hass)
    client._last_carbon = {"dev1": {"carbonFilterStatus": "good"}}
    with (
        patch.object(client, "async_update_token", AsyncMock()),
        patch.object(client, "async_load_devices", AsyncMock()),
        patch.object(client, "async_get_impact_metrics", AsyncMock(return_value={})),
        patch.object(
            client,
            "async_get_carbon_status",
            AsyncMock(side_effect=MillApiClientAuthenticationError("403")),
        ),
        patch("custom_components.mill.api.websockets.connect", return_value=_fake_ws({"a": 1})),
    ):
        data = await client.async_get_data()
    assert data == {"dev1": {"a": 1, "carbonFilterStatus": "good"}}
