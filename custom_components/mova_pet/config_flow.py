"""Single-account setup and reauthentication for Mova Pet."""

import voluptuous as vol

from homeassistant.config_entries import ConfigFlow, OptionsFlow
from homeassistant.const import CONF_EMAIL, CONF_PASSWORD
from homeassistant.core import callback
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.selector import (
    BooleanSelector, SelectSelector, SelectSelectorConfig, TextSelector,
    TextSelectorConfig, TextSelectorType,
)

from .cloud import CloudClient, MovaAuthError, MovaError
from .const import CONF_LOCAL_CATS, CONF_REGION, CONF_SHOW_SIDEBAR, DEFAULT_REGION, DOMAIN, SERVERS

PASSWORD = TextSelector(TextSelectorConfig(type=TextSelectorType.PASSWORD))
SETUP_SCHEMA = vol.Schema({
    vol.Required(CONF_EMAIL): TextSelector(TextSelectorConfig(type=TextSelectorType.EMAIL)),
    vol.Required(CONF_PASSWORD): PASSWORD,
    vol.Required(CONF_REGION, default=DEFAULT_REGION): SelectSelector(SelectSelectorConfig(
        options=list(SERVERS), translation_key="region",
    )),
})


class MovaPetConfigFlow(ConfigFlow, domain=DOMAIN):
    """Set up a MOVAhome account in the UI."""

    VERSION = 1

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        """Open the integration settings."""
        return MovaPetOptionsFlow()

    async def _validate(self, data):
        client = CloudClient(async_get_clientsession(self.hass), data[CONF_EMAIL],
                             data[CONF_PASSWORD], self.hass.config.time_zone,
                             data.get(CONF_REGION, DEFAULT_REGION))
        try:
            if not await client.devices():
                return "no_devices"
        except MovaAuthError:
            return "invalid_auth"
        except MovaError:
            return "cannot_connect"
        return None

    async def async_step_user(self, user_input=None):
        """Collect and check a user's email and password."""
        errors = {}
        if user_input is not None:
            data = {**user_input, CONF_EMAIL: user_input[CONF_EMAIL].strip()}
            await self.async_set_unique_id(data[CONF_EMAIL].casefold())
            self._abort_if_unique_id_configured()
            if error := await self._validate(data):
                errors["base"] = error
            else:
                return self.async_create_entry(title="Mova Pet", data=data)
        return self.async_show_form(step_id="user", data_schema=SETUP_SCHEMA, errors=errors)

    async def async_step_reauth(self, entry_data):
        """Start a password update from an existing config entry."""
        return await self.async_step_reauth_confirm()

    async def async_step_reauth_confirm(self, user_input=None):
        """Replace the saved password when MOVA accepts it."""
        entry = self._get_reauth_entry()
        errors = {}
        if user_input is not None:
            data = {**entry.data, CONF_PASSWORD: user_input[CONF_PASSWORD]}
            if error := await self._validate(data):
                errors["base"] = error
            else:
                result = self.async_update_and_abort(entry, data_updates=data)
                self.hass.config_entries.async_schedule_reload(entry.entry_id)
                return result
        return self.async_show_form(step_id="reauth_confirm",
                                    data_schema=vol.Schema({vol.Required(CONF_PASSWORD): PASSWORD}),
                                    errors=errors)

    async def async_step_reconfigure(self, user_input=None):
        """Change the password for the same MOVA account."""
        entry = self._get_reconfigure_entry()
        errors = {}
        if user_input is not None:
            data = {**entry.data, CONF_PASSWORD: user_input[CONF_PASSWORD]}
            if error := await self._validate(data):
                errors["base"] = error
            else:
                result = self.async_update_and_abort(entry, data_updates=data)
                self.hass.config_entries.async_schedule_reload(entry.entry_id)
                return result
        return self.async_show_form(
            step_id="reconfigure",
            data_schema=vol.Schema({vol.Required(CONF_PASSWORD): PASSWORD}),
            errors=errors,
        )


class MovaPetOptionsFlow(OptionsFlow):
    """Configure the visibility of the Mova Pet sidebar."""

    async def async_step_init(self, user_input=None):
        if user_input is not None:
            return self.async_create_entry(
                title="", data={**self.config_entry.options, **user_input}
            )
        return self.async_show_form(
            step_id="init",
            data_schema=vol.Schema({
                vol.Required(
                    CONF_SHOW_SIDEBAR,
                    default=self.config_entry.options.get(CONF_SHOW_SIDEBAR, True),
                ): BooleanSelector(),
                vol.Optional(
                    CONF_LOCAL_CATS,
                    default=self.config_entry.options.get(CONF_LOCAL_CATS, ""),
                ): TextSelector(TextSelectorConfig(multiline=True)),
            }),
        )
